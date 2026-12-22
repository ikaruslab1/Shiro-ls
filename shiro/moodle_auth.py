"""
Conector de SOLO LECTURA hacia la base de datos MariaDB/MySQL de Moodle local.
Verifica credenciales de usuarios activos ({prefix}user) y resuelve roles
({prefix}role_assignments, {prefix}role, {prefix}context y {prefix}config.siteadmins)
sin realizar jamás escrituras sobre la base de datos de Moodle.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Iterable, Literal, Optional, Set, Tuple

import bcrypt

try:
    from argon2 import PasswordHasher
    from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError
except ImportError:  # pragma: no cover - opcional si Moodle solo usa bcrypt
    PasswordHasher = None  # type: ignore[assignment]
    InvalidHashError = VerificationError = VerifyMismatchError = Exception  # type: ignore[assignment,misc]

try:
    import pymysql
    from pymysql.cursors import DictCursor
except ImportError:  # pragma: no cover
    pymysql = None  # type: ignore[assignment]
    DictCursor = None  # type: ignore[assignment]

from shiro.config_auth import ConfigAuth, validar_prefijo_moodle

RolShiro = Literal["admin", "docente", "alumno"]

# Hash bcrypt dummy precalculado (coste 10) para igualar tiempos cuando el usuario no existe
_DUMMY_BCRYPT_HASH = b"$2b$10$CwTycUXWue0Thq9StjUM0uJ8d2J6f5G4h9i7K2m1N3p5Q7r9S1t2u"
_ARGON2_HASHER = PasswordHasher() if PasswordHasher is not None else None


@dataclass(frozen=True)
class UsuarioMoodle:
    id: int
    username: str
    email: str
    nombre_completo: str
    roles_moodle: Tuple[str, ...]
    rol_shiro: RolShiro

    @property
    def puede_admin(self) -> bool:
        return self.rol_shiro in {"admin", "docente"}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "nombre_completo": self.nombre_completo,
            "roles_moodle": list(self.roles_moodle),
            "rol_shiro": self.rol_shiro,
            "puede_admin": self.puede_admin,
        }


@dataclass(frozen=True)
class ResultadoAuthMoodle:
    ok: bool
    usuario: Optional[UsuarioMoodle]
    motivo: str
    error_conexion: bool = False


def es_hash_moodle_soportado(hash_moodle: str) -> bool:
    """Devuelve True si el valor de mdl_user.password es un hash bcrypt o argon2 válido."""
    if not hash_moodle:
        return False
    h = hash_moodle.strip()
    return h.startswith(("$2y$", "$2b$", "$2a$", "$argon2id$", "$argon2i$"))


def _verificacion_dummy_tiempo() -> None:
    """Ejecuta una verificación bcrypt sintética para mitigar enumeración por tiempo."""
    try:
        bcrypt.checkpw(b"shiro_dummy_password_timing", _DUMMY_BCRYPT_HASH)
    except Exception:
        pass


def verificar_hash_moodle(password: str, hash_moodle: str) -> bool:
    """
    Verifica una contraseña en texto plano contra un hash generado por PHP en Moodle:
    - bcrypt ($2y$, $2b$, $2a$)
    - argon2id / argon2i ($argon2id$, $argon2i$)
    Maneja de forma segura contraseñas > 72 bytes en bcrypt sin lanzar excepciones.
    """
    if not password or not hash_moodle:
        return False

    h = hash_moodle.strip()
    if h.startswith(("$2y$", "$2b$", "$2a$")):
        pw_bytes = password.encode("utf-8")
        # bcrypt admite máximo 72 bytes; rechazar limpiamente evita ValueError en bcrypt>=4
        if len(pw_bytes) > 72:
            return False
        hash_bytes = h.encode("ascii", errors="ignore")
        try:
            return bool(bcrypt.checkpw(pw_bytes, hash_bytes))
        except ValueError:
            # Fallback por compatibilidad con bindings que solo acepten $2b$ en lugar de $2y$
            if hash_bytes.startswith(b"$2y$"):
                try:
                    return bool(bcrypt.checkpw(pw_bytes, b"$2b$" + hash_bytes[4:]))
                except ValueError:
                    return False
            return False

    if h.startswith(("$argon2id$", "$argon2i$")):
        if _ARGON2_HASHER is None:
            return False
        try:
            return bool(_ARGON2_HASHER.verify(h, password))
        except (VerifyMismatchError, InvalidHashError, VerificationError):
            return False

    return False


def resolver_rol_shiro(
    roles_moodle: Iterable[str],
    roles_admin: Iterable[str],
    roles_docente: Iterable[str],
) -> RolShiro:
    """Mapea los shortnames de Moodle al rol jerárquico de Shiro-ls."""
    normalizados = {str(r).strip().lower() for r in roles_moodle if str(r).strip()}
    set_admin = {str(r).strip().lower() for r in roles_admin if str(r).strip()}
    set_docente = {str(r).strip().lower() for r in roles_docente if str(r).strip()}

    if normalizados & set_admin:
        return "admin"
    if normalizados & set_docente:
        return "docente"
    return "alumno"


def _formatear_nombre(row: Dict[str, Any]) -> str:
    partes = [
        str(row.get("firstname") or "").strip(),
        str(row.get("lastname") or "").strip(),
    ]
    completo = " ".join(p for p in partes if p)
    return completo or str(row.get("username") or "").strip()


def _parse_siteadmins(raw_value: Any) -> Set[int]:
    if raw_value is None:
        return set()
    ids: Set[int] = set()
    for parte in str(raw_value).split(","):
        limpia = parte.strip()
        if limpia.isdigit():
            ids.add(int(limpia))
    return ids


class ProveedorMoodleDB:
    """
    Cliente ligero y de SOLO LECTURA contra MariaDB/MySQL de Moodle local.
    Abre conexiones cortas con timeout acotado para evitar saturar conexiones en KAMRUI E3B.
    """

    def __init__(self, config: ConfigAuth) -> None:
        self.config = config
        self.prefix = validar_prefijo_moodle(config.moodle_db_prefix)

    def _conectar(self):
        if pymysql is None:
            raise RuntimeError("PyMySQL no está instalado en el entorno Python.")
        kwargs: Dict[str, Any] = {
            "user": self.config.moodle_db_user,
            "password": self.config.moodle_db_password,
            "database": self.config.moodle_db_name,
            "charset": "utf8mb4",
            "connect_timeout": self.config.moodle_db_timeout_seg,
            "read_timeout": self.config.moodle_db_timeout_seg,
            "write_timeout": self.config.moodle_db_timeout_seg,
            "autocommit": True,
            "cursorclass": DictCursor,
        }
        if self.config.moodle_db_socket:
            kwargs["unix_socket"] = self.config.moodle_db_socket
        else:
            kwargs["host"] = self.config.moodle_db_host
            kwargs["port"] = self.config.moodle_db_port

        conn = pymysql.connect(**kwargs)
        with conn.cursor() as cur:
            cur.execute("SET SESSION TRANSACTION READ ONLY")
        return conn

    def verificar_conexion(self) -> bool:
        """Comprueba si MariaDB de Moodle responde y el usuario RO puede consultar."""
        if not self.config.db_configurada:
            return False
        conn = None
        try:
            conn = self._conectar()
            with conn.cursor() as cur:
                cur.execute(f"SELECT 1 AS ok FROM `{self.prefix}config` WHERE name = 'siteadmins' LIMIT 1")
                cur.fetchone()
            return True
        except Exception:
            return False
        finally:
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

    def _consultar_roles_en_cursor(self, cur, user_id: int) -> Set[str]:
        p = self.prefix
        sql_roles = (
            f"SELECT DISTINCT r.shortname "
            f"FROM `{p}role_assignments` ra "
            f"INNER JOIN `{p}role` r ON r.id = ra.roleid "
            f"INNER JOIN `{p}context` c ON c.id = ra.contextid "
            f"WHERE ra.userid = %s AND c.contextlevel IN (10, 40, 50)"
        )
        cur.execute(sql_roles, (user_id,))
        roles: Set[str] = {
            str(r["shortname"]).strip().lower()
            for r in (cur.fetchall() or [])
            if r and r.get("shortname")
        }

        cur.execute(f"SELECT value FROM `{p}config` WHERE name = 'siteadmins' LIMIT 1")
        row_admin = cur.fetchone()
        if row_admin and user_id in _parse_siteadmins(row_admin.get("value")):
            roles.add("siteadmin")

        return roles

    def _construir_usuario(self, row: Dict[str, Any], roles_moodle: Set[str]) -> UsuarioMoodle:
        rol_shiro = resolver_rol_shiro(
            roles_moodle,
            self.config.roles_admin,
            self.config.roles_docente,
        )
        return UsuarioMoodle(
            id=int(row["id"]),
            username=str(row.get("username") or "").strip(),
            email=str(row.get("email") or "").strip(),
            nombre_completo=_formatear_nombre(row),
            roles_moodle=tuple(sorted(roles_moodle)),
            rol_shiro=rol_shiro,
        )

    def autenticar(self, identificador: str, password: str) -> ResultadoAuthMoodle:
        """
        Autentica un usuario de Moodle por username o email y resuelve sus roles.
        Nunca expone detalles internos de la cuenta en caso de error; devuelve `motivo`
        para auditoría interna segura.
        """
        ident_norm = (identificador or "").strip().lower()
        if not ident_norm or not password:
            _verificacion_dummy_tiempo()
            return ResultadoAuthMoodle(ok=False, usuario=None, motivo="empty_credentials")

        p = self.prefix
        sql_user = (
            f"SELECT id, username, email, password, firstname, lastname, auth, "
            f"deleted, suspended, confirmed "
            f"FROM `{p}user` "
            f"WHERE (LOWER(username) = %s OR LOWER(email) = %s) AND deleted = 0 "
            f"LIMIT 2"
        )

        conn = None
        try:
            conn = self._conectar()
            with conn.cursor() as cur:
                cur.execute(sql_user, (ident_norm, ident_norm))
                filas = list(cur.fetchall() or [])

                if not filas:
                    _verificacion_dummy_tiempo()
                    return ResultadoAuthMoodle(ok=False, usuario=None, motivo="user_not_found")

                fila: Optional[Dict[str, Any]] = None
                if len(filas) == 1:
                    fila = filas[0]
                else:
                    for cand in filas:
                        if str(cand.get("username") or "").strip().lower() == ident_norm:
                            fila = cand
                            break
                    if fila is None:
                        _verificacion_dummy_tiempo()
                        return ResultadoAuthMoodle(ok=False, usuario=None, motivo="ambiguous_email")

                username = str(fila.get("username") or "").strip().lower()
                if username == "guest":
                    _verificacion_dummy_tiempo()
                    return ResultadoAuthMoodle(ok=False, usuario=None, motivo="guest_blocked")

                if int(fila.get("suspended") or 0) != 0:
                    _verificacion_dummy_tiempo()
                    return ResultadoAuthMoodle(ok=False, usuario=None, motivo="suspended")

                if int(fila.get("confirmed") or 0) != 1:
                    _verificacion_dummy_tiempo()
                    return ResultadoAuthMoodle(ok=False, usuario=None, motivo="unconfirmed")

                hash_guardado = str(fila.get("password") or "")
                if not es_hash_moodle_soportado(hash_guardado):
                    _verificacion_dummy_tiempo()
                    return ResultadoAuthMoodle(ok=False, usuario=None, motivo="unsupported_auth")

                if not verificar_hash_moodle(password, hash_guardado):
                    return ResultadoAuthMoodle(ok=False, usuario=None, motivo="bad_password")

                roles = self._consultar_roles_en_cursor(cur, int(fila["id"]))
                usuario = self._construir_usuario(fila, roles)
                return ResultadoAuthMoodle(ok=True, usuario=usuario, motivo="ok")
        except Exception as err:
            return ResultadoAuthMoodle(
                ok=False,
                usuario=None,
                motivo=f"db_error:{type(err).__name__}",
                error_conexion=True,
            )
        finally:
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

    def consultar_usuario_y_roles(self, moodle_user_id: int) -> Tuple[Optional[UsuarioMoodle], bool]:
        """
        Revalida periódicamente que un usuario de Moodle siga activo (deleted=0,
        suspended=0, confirmed=1) y actualiza sus roles vigentes.
        Devuelve (UsuarioMoodle | None, error_conexion: bool).
        """
        p = self.prefix
        sql = (
            f"SELECT id, username, email, firstname, lastname, deleted, suspended, confirmed "
            f"FROM `{p}user` WHERE id = %s LIMIT 1"
        )
        conn = None
        try:
            conn = self._conectar()
            with conn.cursor() as cur:
                cur.execute(sql, (int(moodle_user_id),))
                fila = cur.fetchone()
                if not fila:
                    return None, False
                username = str(fila.get("username") or "").strip().lower()
                if (
                    username == "guest"
                    or int(fila.get("deleted") or 0) != 0
                    or int(fila.get("suspended") or 0) != 0
                    or int(fila.get("confirmed") or 0) != 1
                ):
                    return None, False
                roles = self._consultar_roles_en_cursor(cur, int(fila["id"]))
                return self._construir_usuario(fila, roles), False
        except Exception:
            return None, True
        finally:
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass

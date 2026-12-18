
from getpass import getpass

from database.connection import SessionLocal
from app.models.user import User
from app.security.auth import hash_password


email = "diego.nunez@precisionglobal.com"

password = getpass("Nueva contraseña de administrador: ")
confirmation = getpass("Repetir contraseña: ")

if len(password) < 12:
    raise SystemExit("La contraseña debe tener al menos 12 caracteres.")

if password != confirmation:
    raise SystemExit("Las contraseñas no coinciden.")

db = SessionLocal()

try:
    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise SystemExit("No se encontró la cuenta.")

    user.password = hash_password(password)
    db.commit()

    print("Contraseña de administrador actualizada correctamente.")

finally:
    db.close()

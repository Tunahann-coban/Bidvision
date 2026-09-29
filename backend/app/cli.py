import argparse
import getpass
import sys

from sqlalchemy import select

from app.db import SessionLocal
from app.models import Role, User
from app.security import hash_password

MIN_PASSWORD_LEN = 12


def create_user(email: str, role: Role) -> None:
    email = email.strip().lower()
    password = getpass.getpass("Parola: ")
    if len(password) < MIN_PASSWORD_LEN:
        sys.exit(f"Parola en az {MIN_PASSWORD_LEN} karakter olmalı.")
    if password != getpass.getpass("Parola (tekrar): "):
        sys.exit("Parolalar eşleşmiyor.")

    with SessionLocal() as db:
        if db.scalar(select(User).where(User.email == email)):
            sys.exit("Bu e-postayla bir kullanıcı zaten var.")
        db.add(User(email=email, password_hash=hash_password(password), role=role))
        db.commit()
    print(f"Oluşturuldu: {email} ({role.value})")


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m app.cli")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("create-user", help="Yeni kullanıcı oluşturur")
    p.add_argument("--email", required=True)
    p.add_argument("--role", choices=[r.value for r in Role], default=Role.viewer.value)

    args = parser.parse_args()
    if args.command == "create-user":
        create_user(args.email, Role(args.role))


if __name__ == "__main__":
    main()
from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    user = User(
        username="selenium_test",
        email="selenium_test@example.com"
    )
    user.set_password("test1234")

    db.session.add(user)
    db.session.commit()

    print("Base de datos Selenium preparada correctamente.")
    print("Usuario de prueba creado: selenium_test")

# Seguimiento de órdenes de producción

Django, Django REST Framework, React y SQLite.
Probado con Python 3.13 y Node 26.

## Instalación y configuración

Se necesita tener instalado Git, Python 3.13 y Node.js.

```
git clone https://github.com/joelcoki/produccion.git
cd produccion
```

No requiere configuración adicional: usa SQLite y la base de datos se crea con `migrate`.

## Backend (Windows)

```
cd backend
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata datos
python manage.py runserver
```

## Frontend (en otra terminal)

```
cd frontend
npm install
npm run dev
```

Abrir http://localhost:5173

## Pruebas

En la carpeta backend, con el entorno activado:

```
python manage.py test
```

## Preguntas de análisis

**¿Qué decisiones de arquitectura tomé y por qué?**
Separé el backend (API) del frontend (React). Las reglas de los avances están en services.py para tenerlas en un solo lugar y probarlas fácil. Usé SQLite porque no requiere instalar un servidor.

**¿Cómo evito inconsistencias con dos operadores a la vez?**
El avance se guarda dentro de una transacción. En SQLite uso el modo IMMEDIATE, así una escritura espera a la otra. select_for_update bloquea la orden si se cambia a PostgreSQL.

**¿Cómo validaría que sirve a los operadores?**
Les pediría usarla en un turno real, observaría dónde se confunden o tardan y ajustaría con sus comentarios.

**¿Qué mejoraría con más tiempo?**
Usuarios y permisos, registrar quién hizo cada avance, corrección de capturas erróneas, filtros y PostgreSQL.

**¿Cuál fue el principal reto técnico?**
La verdad, al principio no entendía muy bien cómo usar todo esto ni por dónde empezar, pero lo fui sacando paso a paso con ayuda de IA. Lo que más me costó entender fue qué pasa si dos operadores registran al mismo tiempo, porque SQLite no hace caso al select_for_update. Se arregló poniendo el modo IMMEDIATE, que hace que uno espere a que el otro termine.

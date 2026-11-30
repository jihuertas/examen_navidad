IES Hermanos Machado · 2.º DAW · Desarrollo Web en Entorno Servidor  
Curso 2026/2027 \| Duración: 90 minutos \| Calificación: 10 puntos

Nombre y apellidos:
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

# Navidad en la ciudad

El Ayuntamiento de Dos Hermanas quiere desarrollar una aplicación web para gestionar las
actividades que se celebrarán en la ciudad durante las fiestas
navideñas: mercados, conciertos, talleres, espectáculos y otras
actividades culturales. La aplicación almacenará información sobre las
actividades, los lugares donde se celebran, las entidades que las
organizan y sus fichas informativas.

# 1. Material proporcionado

Se proporciona el proyecto navidad y la aplicación eventos configurados,
las URL, la plantilla consultas.html, el script carga_datos.py y la
vista consultas() preparada para incorporar las soluciones.

Únicamente será necesario modificar eventos/models.py y
eventos/views.py, además de generar las migraciones. No es necesario
crear un proyecto, modificar el HTML, configurar el panel de
administración ni utilizar un gestor distinto de SQLite.

# 2. Creación del modelo de datos (4 puntos)

Implementa los cuatro modelos respetando los nombres, tipos, atributos y
relaciones indicados. No es necesario definir manualmente las claves
primarias.

```mermaid
erDiagram
    Lugar ||--o{ Actividad : acoge
    Organizador }o--o{ Actividad : organiza
    Actividad ||--o| FichaActividad : tiene
    Lugar {
        int id PK
        string nombre UK
        string direccion
        int aforo
    }
    Organizador {
        int id PK
        string nombre UK
        string email
        boolean activo
    }
    Actividad {
        int id PK
        string nombre UK
        date fecha
        decimal precio
        boolean cancelada
        int lugar FK
    }
    FichaActividad {
        int id PK
        int actividad FK,UK
        string descripcion
        int edad_minima
        boolean requiere_inscripcion
    }
```

# 2.1. Modelos y relaciones

## Lugar

| **Atributo** | **Tipo**             | **Características**         |
|--------------|----------------------|-----------------------------|
| nombre       | CharField            | Máx. 100 caracteres. Único. |
| direccion    | CharField            | Máx. 200 caracteres.        |
| aforo        | PositiveIntegerField | Capacidad del lugar.        |

## Organizador

| **Atributo** | **Tipo**     | **Características**         |
|--------------|--------------|-----------------------------|
| nombre       | CharField    | Máx. 100 caracteres. Único. |
| email        | EmailField   | Correo electrónico.         |
| activo       | BooleanField | Por defecto: verdadero.     |

## Actividad

| **Atributo**  | **Tipo**        | **Características**              |
|---------------|-----------------|----------------------------------|
| nombre        | CharField       | Máx. 100 caracteres. Único.      |
| fecha         | DateField       | Fecha de celebración.            |
| precio        | DecimalField    | 6 dígitos en total, 2 decimales. |
| cancelada     | BooleanField    | Por defecto: falso.              |
| lugar         | ForeignKey      | Relación con Lugar.              |
| organizadores | ManyToManyField | Relación con Organizador.        |

## FichaActividad

| **Atributo**         | **Tipo**             | **Características**          |
|----------------------|----------------------|------------------------------|
| actividad            | OneToOneField        | Relación con Actividad.      |
| descripcion          | TextField            | Descripción de la actividad. |
| edad_minima          | PositiveIntegerField | Por defecto: 0.              |
| requiere_inscripcion | BooleanField         | Por defecto: falso.          |

# 2.2. Condiciones de integridad y relaciones

- Una actividad se celebra en un único lugar; un lugar puede tener
  varias actividades. No se podrá eliminar un lugar con actividades
  asociadas. La relación inversa desde Lugar se llamará actividades.

- Una actividad puede tener varios organizadores y un organizador puede
  participar en varias actividades. La relación inversa desde
  Organizador se llamará actividades. No se utilizará un modelo
  intermedio personalizado.

- El precio no podrá ser negativo. Establece esta restricción a nivel de
  base de datos.

- Cada actividad podrá tener como máximo una ficha. Cada ficha estará
  asociada obligatoriamente a una actividad. Si se elimina la actividad,
  se eliminará su ficha. La relación inversa desde Actividad se llamará
  ficha.

## Representación textual

Todos los modelos deberán implementar \_\_str\_\_(): Lugar, Organizador
y Actividad devolverán su nombre; FichaActividad devolverá el nombre de
la actividad asociada.

# 3. Migraciones y carga de datos

Genera y aplica las migraciones correspondientes. A continuación,
ejecuta el script proporcionado:

python manage.py shell \< carga_datos.py

No modifiques el script ni introduzcas datos manualmente. Ejecútalo una
única vez sobre una base de datos sin los datos del examen. Se cargarán
3 lugares, 4 organizadores, 8 actividades y 4 fichas.

Configura el proyecto para que se puedan ver los datos en el apartado admin del proyecto.

# 4. Consultas ORM (3 puntos)

Completa la función consultas() de eventos/views.py. Sustituye el valor
de alumno por tu nombre y apellidos y el valor None de cada variable c01
a c10 por la consulta correspondiente. Cada consulta vale 0,30 puntos.

## C01. Actividades no canceladas

Obtén el número total de actividades no canceladas.

## C02. Actividades gratuitas

Obtén las actividades gratuitas no canceladas, ordenadas alfabéticamente
por nombre.

## C03. Actividades entre 5 y 10 euros

Obtén las actividades no canceladas con precio entre 5 y 10 euros, ambos
incluidos, ordenadas por fecha ascendente.


## C04. Actividades en Plaza Mayor

Obtén las actividades que se celebran en Plaza Mayor, ordenadas por
fecha ascendente.

## C05. Actividades del Ayuntamiento

Obtén las actividades en las que participa el Ayuntamiento, ordenadas
por fecha ascendente.

## C06. Actividades con inscripción

Obtén las actividades cuya ficha requiere inscripción, ordenadas por
fecha ascendente.

## C07. Precio medio

Calcula el precio medio de las actividades de pago no canceladas.
Excluye las gratuitas y canceladas.

## C08. Actividades por lugar

Obtén todos los lugares con el número de actividades asociadas,
incluidas las canceladas, ordenados alfabéticamente. Incluye los lugares
sin actividades (cero). El atributo calculado deberá llamarse total.

## C09. Actividades sin ficha informativa

Obtén las actividades sin ficha informativa, ordenadas por fecha
ascendente.

## C10. Organizadores con mayor participación

Obtén los organizadores que participan en tres o más actividades,
incluidas las canceladas, ordenados alfabéticamente.

## Formato de los resultados

| **Variable** | **Resultado esperado**                           |
|--------------|--------------------------------------------------|
| c01          | Número entero.                                   |
| c02–c06, c09 | QuerySet de objetos Actividad.                   |
| c07          | Valor numérico del precio medio.                 |
| c08          | QuerySet de objetos Lugar con el atributo total. |
| c10          | QuerySet de objetos Organizador.                 |

# 4.1. Condiciones de realización

- Utiliza el ORM de Django. No se permite SQL directo ni introducir
  manualmente los resultados.

- No utilices bucles Python para filtrar, ordenar, contar o agregar
  cuando pueda hacerlo el ORM.

- Las consultas deben funcionar aunque cambien los datos. Puedes añadir
  las importaciones necesarias.

- No modifiques los nombres de las variables ni el diccionario de
  contexto. No es necesario utilizar values() ni values_list().

# 5. Comprobación del funcionamiento

Inicia el servidor de desarrollo y accede a
http://127.0.0.1:8000/. Comprueba que se muestran
correctamente los resultados y que no se producen errores. No modifiques
la plantilla HTML.

# 6. Cuestionario teórico-práctico (3 puntos)

Completa el cuestionario de Google Forms proporcionado por el
profesorado: 15 preguntas, 0,20 puntos por respuesta correcta.
Contenidos: modelos, campos, restricciones, relaciones directas e
inversas, borrado, migraciones, creación, modificación y eliminación de
objetos, filtros, ordenación, agregaciones y anotaciones.

# 7. Entrega

Entrega un archivo ZIP denominado Apellidos_Nombre_UT4.zip mediante la
plataforma Google Classroom del módulo que contenga todo el proyecto.
Excluye .venv, \_\_pycache\_\_ ...

Debes incluir también una captura de pantalla con el resultado de la web de consultas en el que se vean tus soluciones.

Antes de entregar, comprueba tu nombre en views.py, los cuatro modelos,
las migraciones, la carga de datos, las diez consultas, su visualización
y el envío del cuestionario.

# 8. Criterios de calificación

| **Apartado**                                       | **Puntos** |
|----------------------------------------------------|------------|
| Modelos y campos                                   | 1,50       |
| Relación ForeignKey                                | 0,50       |
| Relación OneToOneField                             | 0,50       |
| Relación ManyToManyField                           | 0,50       |
| Restricciones, relaciones inversas y \_\_str\_\_() | 0,50       |
| Migraciones                                        | 0,50       |
| Consultas ORM                                      | 3,00       |
| Cuestionario                                       | 3,00       |
| TOTAL                                              | 10,00      |

Tiempo orientativo: modelos 30 min; migraciones y carga 5 min;
consultas 35 min; cuestionario 15 min; comprobación y entrega 5 min.

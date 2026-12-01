# Resultados esperados – UT4. Persistencia y ORM de Django

**Proyecto: Navidad en la ciudad**

## C01. Número de actividades no canceladas

**7 actividades**

## C02. Actividades gratuitas y no canceladas, ordenadas por nombre

- Belén viviente
- Espectáculo de luces
- Mercado navideño

## C03. Actividades no canceladas con precio entre 5 y 10 euros, ordenadas por fecha

- Concierto de villancicos
- Taller de adornos
- Taller de galletas

## C04. Actividades celebradas en Plaza Mayor, ordenadas por fecha

- Mercado navideño
- Belén viviente
- Espectáculo de luces

## C05. Actividades organizadas por el Ayuntamiento, ordenadas por fecha

- Mercado navideño
- Concierto de villancicos
- Espectáculo de luces
- Gala solidaria

## C06. Actividades cuya ficha requiere inscripción, ordenadas por fecha

- Taller de adornos
- Taller de galletas
- Gala solidaria

## C07. Precio medio de las actividades de pago no canceladas

**11,25 €**

## C08. Lugares y número de actividades asociadas, ordenados por nombre

| Lugar | Número de actividades |
|---|---:|
| Casa de la Cultura | 2 |
| Plaza Mayor | 3 |
| Teatro Municipal | 3 |

## C09. Actividades sin ficha informativa, ordenadas por fecha

- Mercado navideño
- Belén viviente
- Musical de Navidad
- Espectáculo de luces

## C10. Organizadores que participan en tres o más actividades, ordenados por nombre

- Asociación Vecinal
- Ayuntamiento
- Coro Municipal

## Comprobación de la carga inicial de datos

| Modelo | Registros |
|---|---:|
| Lugar | 3 |
| Organizador | 4 |
| Actividad | 8 |
| FichaActividad | 4 |

## Criterios de corrección

Cada consulta correcta vale 0,30 puntos. Puntuación máxima: 3 puntos.

Las consultas C08, C09 y C10 incluyen las actividades canceladas, según sus enunciados.

Resultados calculados a partir de los datos del script de carga, sin ejecutar el proyecto Django.

# Tarea Semana 3: Programación Tradicional vs Programación Orientada a Objetos

**Estudiante:** Sandra Nataly Gonzalez Zambrano
**Asignatura:** Programación Orientada a Objetos
**Universidad:** Universidad Estatal Amazónica (UEA)

## Descripción de los programas

- **programacion_tradicional/tradicional.py:** registra y muestra los datos de una
  mascota (nombre, especie y edad) usando solo variables y funciones. Los datos
  se piden por teclado.
- **programacion_poo/:** resuelve el mismo problema con la clase `Mascota`
  (en `mascota.py`), que tiene los atributos nombre, especie y edad, y los métodos
  `mostrar_informacion()` y `hacer_sonido()`. En `main.py` se crean dos objetos
  y se ejecutan sus métodos.

## Reflexión

En la programación tradicional los datos (nombre, especie, edad) están en variables
sueltas y las funciones trabajan sobre ellas, por lo que si hay varias mascotas el
código se vuelve repetitivo y más difícil de organizar. En la programación
orientada a objetos, los datos y las acciones se agrupan en una sola clase, y cada
mascota es un objeto con sus propios atributos y métodos. Esto hace el código más
ordenado, reutilizable y fácil de mantener, aunque requiere entender conceptos
como clase, objeto y abstracción. Para problemas pequeños el enfoque tradicional es
más rápido, pero para sistemas que crecen, la POO es más adecuada.
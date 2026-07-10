from django.db import models
from .exceptions import LibroNoDisponibleError

class Estudiante(models.Model):

    codigo = models.CharField(
        max_length=20,
        unique=True
    )

    nombre = models.CharField(
        max_length=100
    )

    carrera = models.CharField(
        max_length=100
    )


    def __str__(self):
        return self.nombre



class Libro(models.Model):

    isbn = models.CharField(
        max_length=20,
        unique=True
    )

    titulo = models.CharField(
        max_length=150
    )

    autor = models.CharField(
        max_length=100
    )

    disponible = models.BooleanField(
        default=True
    )


    def prestar(self):
        """
        Cambia el estado del libro cuando se presta
        """

        if not self.disponible:
            return False

        self.disponible = False
        self.save()

        return True



    def devolver(self):
        """
        Cambia el estado del libro cuando se devuelve
        """

        if self.disponible:
            return False

        self.disponible = True
        self.save()

        return True



    def __str__(self):
        return self.titulo




class Prestamo(models.Model):

    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.CASCADE,
        related_name="prestamos"
    )

    libro = models.ForeignKey(
        Libro,
        on_delete=models.CASCADE,
        related_name="prestamos"
    )

    fecha_prestamo = models.DateField(
        auto_now_add=True
    )

    fecha_devolucion = models.DateField(
        null=True,
        blank=True
    )

    activo = models.BooleanField(
        default=True
    )


    def save(self, *args, **kwargs):

        # Solo cuando se crea un préstamo nuevo
        if self.pk is None:

            if not self.libro.disponible:
                raise LibroNoDisponibleError(
                    "El libro ya está prestado"
                )

            self.libro.prestar()


        super().save(*args, **kwargs)



    def devolver(self):

        if not self.activo:
            raise Exception(
                "El préstamo ya fue cerrado"
            )

        self.activo = False
        self.libro.devolver()
        self.save()


    def __str__(self):
        return f"{self.estudiante} - {self.libro}"


 
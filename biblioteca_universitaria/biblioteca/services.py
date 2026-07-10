from .models import Estudiante, Libro, Prestamo
from .exceptions import (
    LibroNoDisponibleError,
    EstudianteDuplicadoError,
    LibroNoPrestadoError,
    PrestamoDuplicadoError
)



class BibliotecaService:


    def registrarEstudiante(self, codigo, nombre, carrera):

        if Estudiante.objects.filter(codigo=codigo).exists():
            raise EstudianteDuplicadoError(
                "El estudiante ya está registrado"
            )


        estudiante = Estudiante.objects.create(
            codigo=codigo,
            nombre=nombre,
            carrera=carrera
        )

        return estudiante



    def prestarLibro(self, estudiante, libro):

        # Revisar disponibilidad
        if not libro.disponible:
            raise LibroNoDisponibleError(
                "El libro no está disponible"
            )


        # Revisar préstamo repetido
        if Prestamo.objects.filter(
            estudiante=estudiante,
            libro=libro,
            activo=True
        ).exists():

            raise PrestamoDuplicadoError(
                "El estudiante ya tiene este libro"
            )


        prestamo = Prestamo.objects.create(
            estudiante=estudiante,
            libro=libro,
            activo=True
        )


        libro.prestar()


        return prestamo



    def devolverLibro(self, prestamo):

        if not prestamo.activo:
            raise LibroNoPrestadoError(
                "El libro no tiene un préstamo activo"
            )


        prestamo.devolver()


        return prestamo
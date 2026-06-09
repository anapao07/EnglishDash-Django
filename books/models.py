from django.db import models
from students.models import Student 

class Book(models.Model):
    title = models.CharField(max_length=100, verbose_name="Título del Libro")
    description = models.TextField(blank=True, verbose_name="Descripción")

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"

    def __str__(self):
        return self.title


class Lesson(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="lessons", verbose_name="Libro")
    number = models.PositiveIntegerField(verbose_name="Número de Lección")
    title = models.CharField(max_length=150, blank=True, verbose_name="Nombre de la Lección")

    class Meta:
        verbose_name = "Lección"
        verbose_name_plural = "Lecciones"
        ordering = ['number']
        unique_together = ('book', 'number') # Evita duplicar el número de lección 

    def __str__(self):
        return f"{self.book.title} - Lesson {self.number}"

    @property
    def has_exam(self):
        """Saber si esta lección tiene examen (Cada 2 lecciones)"""
        return self.number % 2 == 0


class StudentProgress(models.Model):
    """Registra el avance actual en tiempo real"""
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="progress", verbose_name="Alumno")
    current_book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True, verbose_name="Libro Actual")
    current_lesson = models.ForeignKey(Lesson, on_delete=models.SET_NULL, null=True, verbose_name="Lección Actual")
    last_updated = models.DateTimeField(auto_now=True, verbose_name="Última actualización")

    class Meta:
        verbose_name = "Progreso de Alumno"
        verbose_name_plural = "Progresos de Alumnos"

    def __str__(self):
        return f"Progreso de {self.student} - {self.current_book} (Lección {self.current_lesson.number if self.current_lesson else 0})"


class AttendanceClass(models.Model):
    """Historial para que el alumno revise sus clases"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attended_classes", verbose_name="Alumno")
    date = models.DateField(verbose_name="Fecha de la Clase")
    lesson_covered = models.ForeignKey(Lesson, on_delete=models.PROTECT, verbose_name="Lección Vista")
    notes = models.TextField(blank=True, verbose_name="Notas de la clase")

    class Meta:
        verbose_name = "Clase Grabada / Historial"
        verbose_name_plural = "Historial de Clases"
        ordering = ['-date']

    def __str__(self):
        return f"Clase de {self.student} - {self.date} (Lección {self.lesson_covered.number})"


class ExamRecord(models.Model):
    """Registro de exámenes orales y escritos (Cada 2 lecciones)"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="exams", verbose_name="Alumno")
    after_lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, verbose_name="Examen tras Lección")
    
    oral_grade = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Nota Oral")
    written_grade = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Nota Escrita")
    date_taken = models.DateField(auto_now_add=True, verbose_name="Fecha del Examen")

    class Meta:
        verbose_name = "Registro de Examen"
        verbose_name_plural = "Registro de Exámenes"
        unique_together = ('student', 'after_lesson')

    def __str__(self):
        return f"Examen de {self.student} (Lección {self.after_lesson.number})"
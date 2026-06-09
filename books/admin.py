from django.contrib import admin
from books.models import Book, Lesson, Student, StudentProgress, ExamRecord, AttendanceClass


admin.site.register(Book)
admin.site.register(Lesson)
admin.site.register(Student)
admin.site.register(StudentProgress)
admin.site.register(AttendanceClass)
admin.site.register(ExamRecord)


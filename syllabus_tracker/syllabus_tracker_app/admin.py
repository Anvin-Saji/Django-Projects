from django.contrib import admin
from .models import *
#from import_export.admin import ImportExportModelAdmin
# Register your models here.
class MasterAdmin(admin.ModelAdmin):
     #in order to exclude the field 'created_user' from the form
     exclude = ['created_user']
     list_per_page=4
     def has_delete_permission(self, request, obj = None):
          return False
class TransactionAdmin(admin.ModelAdmin):
     exclude=['created_user']
     list_per_page=4
     def has_delete_permission(self,request,obj=None):
          return False
class CourseAdmin(MasterAdmin):
     list_display = ["course",'isactive']

class DayAdmin(MasterAdmin):
     list_display = ['day','isactive']
class SyllabusAdmin(MasterAdmin):
     list_display = ['syllabus','isactive']
class TaskAdmin(MasterAdmin):
     list_display = ['task','isactive']
class CourseSyllabusAdmin(TransactionAdmin):
     list_display = ['course','day','get_syllabus']
     filter_vertical=['syllabus']
     def get_syllabus(self,obj):
          print(obj)
          return",".join([p.syllabus for p in obj.syllabus.all()])
     get_syllabus.allow_tags = True
     get_syllabus.short_description ="Topics"
class CourseTaskAdmin(TransactionAdmin):
     list_display = ['course','day','get_task']
     filter_horizontal=['task']
     def get_task(self,obj):
          return",".join([p.task for p in obj.task.all()])
     get_task.short_description="Task"
admin.site.register(Course,CourseAdmin)
admin.site.register(Day,DayAdmin)
admin.site.register(Syllabus,SyllabusAdmin)
admin.site.register(Task,TaskAdmin)
admin.site.register(CouseSyllabus,CourseSyllabusAdmin)
admin.site.register(CourseTask,CourseTaskAdmin)
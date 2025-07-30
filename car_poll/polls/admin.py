from django.contrib import admin

from .models import Question, Choice

admin.site.site_header = 'Car Poll Admin'
admin.site.site_title = 'Car Poll Admin area'
admin.site.siteheader = 'Car Poll Admin'
admin.site.index_title = 'welcome to the Car Poll Admin area'


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    fieldset = [(None,{'fields':['question_text']}),
    ('Date Information'),{'feilds':['pub_date'], 'classes': ['collapse']},]
    inlines = [ChoiceInline]


# admin.site.register(Question)
# admin.site.register(Choice)
admin.site.register(Question, QuestionAdmin)

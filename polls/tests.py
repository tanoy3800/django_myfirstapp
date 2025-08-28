import datetime
from django.test import TestCase
from django.utils import timezone
from .models import Question

class QuestionModelTests(TestCase):
    def test_was_published_recently_with_future_question(self):
        future_time = timezone.now() + datetime.timedelta(days=30)
        q = Question(pub_date=future_time, question_text="Future?")
        self.assertIs(q.was_published_recently(), False)

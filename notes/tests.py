from django.test import TestCase
from django.urls import reverse

from .models import Note


class NotePageTest(TestCase):

    def test_notes_page_loads(self):
        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)

    def test_create_note(self):
        note = Note.objects.create(
            title="Test Note",
            content="This is a test note."
        )

        self.assertEqual(note.title, "Test Note")
        self.assertEqual(note.content, "This is a test note.")

    def test_note_detail_page_loads(self):
        note = Note.objects.create(
            title="Test Note",
            content="Testing the detail page."
        )

        response = self.client.get(
            reverse("note_detail", args=[note.pk])
        )

        self.assertEqual(response.status_code, 200)

    def test_note_update_page_loads(self):
        note = Note.objects.create(
            title="Old Title",
            content="Old content."
        )

        response = self.client.get(
            reverse("note_update", args=[note.pk])
        )

        self.assertEqual(response.status_code, 200)

    def test_note_delete_page_loads(self):
        note = Note.objects.create(
            title="Delete Me",
            content="This note will be deleted."
        )

        response = self.client.get(
            reverse("note_delete", args=[note.pk])
        )

        self.assertEqual(response.status_code, 200)

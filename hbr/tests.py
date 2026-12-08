from django.test import TestCase
from rest_framework.test import APITestCase

from hbr.models.user import User
from .models import community

class CommunityAPITest(APITestCase):
    def setUp(self):
        community.objects.create(name="Comunidade de teste", owner="teste")
        resposta = self.client.get("/api/communities/")
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data[0]["name"], "Comunidade de teste")

    def test_create_community(self):
        resposta = self.client.post("/api/communities/", {"name": "Nova Comunidade"}, format='json')
        self.assertEqual(resposta.status_code, 201)
    
    def test_dono_exclui(self):
        c = community.objects.create(name='A', active=True, owner=self.user)
        resp = self.client.delete(f'{self.url}{c.id}/')
        self.assertEqual(resp.status_code, 204)
        self.assertFalse(community.objects.filter(id=c.id).exists())

    def test_outro_usuario_nao_exclui(self):
        c = community.objects.create(name='A', active=True, owner=self.other)
        resp = self.client.delete(f'{self.url}{c.id}/')
        self.assertEqual(resp.status_code, 403)
        self.assertTrue(community.objects.filter(id=c.id).exists())

    def test_sem_login_nao_exclui(self):
        c = community.objects.create(name='A', active=True, owner=self.user)
        self.client.force_authenticate(user=None)
        resp = self.client.delete(f'{self.url}{c.id}/')
        self.assertIn(resp.status_code, (401, 403))
        self.assertTrue(community.objects.filter(id=c.id).exists())

    def test_excluir_inexistente(self):
        resp = self.client.delete(f'{self.url}9999/')
        self.assertEqual(resp.status_code, 404)
        
    def test_delete_rota_nova(self):
        c = community.objects.create(name='A', active=True, owner=self.user)
        resp = self.client.delete(f'/api/communities/delete/{c.id}/')
        self.assertEqual(resp.status_code, 204)

    def test_delete_rota_nova_outro_usuario(self):
        c = community.objects.create(name='A', active=True, owner=self.other)
        resp = self.client.delete(f'/api/communities/delete/{c.id}/')
        self.assertEqual(resp.status_code, 403)
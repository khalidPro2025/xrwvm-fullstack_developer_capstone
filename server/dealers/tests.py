from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Dealer
class SiteTests(TestCase):
 def setUp(self):
  self.dealer=Dealer.objects.create(name='Demo',state='Kansas',city='Wichita',address='Main St')
  self.user=User.objects.create_user('tester',password='safe-test-pass-123')
 def test_static_pages(self):
  for url in ['home','about','contact','register','login']:
   self.assertEqual(self.client.get(reverse(url)).status_code,200)
 def test_filter_and_api(self):
  self.assertContains(self.client.get('/?state=Kansas'),'Demo')
  self.assertEqual(len(self.client.get('/api/dealers/state/Kansas/').json()['dealers']),1)
 def test_review_requires_login(self):
  self.assertEqual(self.client.get(reverse('add_review',args=[self.dealer.pk])).status_code,302)
 def test_post_review(self):
  self.client.force_login(self.user)
  response=self.client.post(reverse('add_review',args=[self.dealer.pk]),{'text':'Excellent accueil','purchase':'on'})
  self.assertEqual(response.status_code,302)
  self.assertContains(self.client.get(reverse('dealer_detail',args=[self.dealer.pk])),'Excellent accueil')

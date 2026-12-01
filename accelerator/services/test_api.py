import copy
import unittest
from fastapi.testclient import TestClient
from app import app, model

client = TestClient(app)

class ApiTests(unittest.TestCase):
    def test_known_review_and_frozen_parameters(self):
        before = copy.deepcopy(model.counts)
        r = client.post('/predict', json={'text': 'cold rude service'})
        assert r.status_code == 200
        assert r.json()['label'] == 'negative'
        assert r.json()['model_version'] == 'reviews-nb-v1'
        assert len(r.json()['trace_id']) == 36
        assert model.counts == before
    
    def test_positive_and_unknown(self):
        assert client.post('/predict',json={'text':'friendly tasty meal'}).json()['label']=='positive'
        assert client.post('/predict',json={'text':'xylophonicxyz'}).json()['label']=='abstain'
    
    def test_reject_blank_and_oversized_payloads(self):
        for text in ['', '   ', 'x'*2001]:
            assert client.post('/predict',json={'text':text}).status_code==422
    
    def test_reject_missing_and_wrong_type(self):
        assert client.post('/predict',json={}).status_code==422
        assert client.post('/predict',json={'text':42}).status_code==422
    
    def test_health_and_missing_executor(self):
        assert client.get('/health').json()['status']=='ok'
        assert client.post('/execute',json={'code':'print(1)'}).status_code==404

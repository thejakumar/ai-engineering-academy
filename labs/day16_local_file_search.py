# Optional extension: first use downloads model weights from the model provider.
# After the model is cached, local encoding can run offline. No business files are uploaded by this code.
from sentence_transformers import SentenceTransformer
import numpy as np
model=SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2',device='cpu')
files=[('orders.csv','Customer purchases, product identifiers and order totals'),('stock.xlsx','Warehouse stock levels and reorder thresholds'),('visits.csv','Website visits and campaign sources'),('customers.xlsx','Customer profiles and purchase frequency')]
vectors=model.encode([description for _,description in files],normalize_embeddings=True)
query=model.encode(['Which files contain customer purchase information?'],normalize_embeddings=True)[0]
scores=vectors@query
for i in np.argsort(-scores)[:3]: print(files[i][0],float(scores[i]))

const movieCode=`import numpy as np
movies = ['Interstellar','The Martian','Arrival','Inception','Home Alone','Avengers','Gravity','Titanic','The Dark Knight','The Hangover']
# Manually assigned illustrative features: Sci-fi, Action, Emotion, Comedy, Space.
vectors = np.array([[10,5,9,1,10],[9,4,7,4,10],[10,2,9,1,3],[9,9,6,1,0],[0,3,5,10,0],[8,10,5,4,5],[8,6,8,0,10],[0,3,10,1,0],[2,10,7,0,0],[0,2,3,10,0]],dtype=float)
def cosine_similarity(a,b):
    a,b=np.asarray(a,dtype=float),np.asarray(b,dtype=float)
    if a.shape != b.shape: raise ValueError('Vector dimensions must match')
    denominator=np.linalg.norm(a)*np.linalg.norm(b)
    if denominator == 0: raise ValueError('Zero vectors are invalid')
    return float(np.dot(a,b)/denominator)
def recommend(query_index=0,k=3):
    scores=[(name,cosine_similarity(vectors[query_index],v)) for i,(name,v) in enumerate(zip(movies,vectors)) if i!=query_index]
    return sorted(scores,key=lambda pair:(-pair[1],pair[0]))[:k]
for name,score in recommend(): print(f'{name:20} Similarity: {score:.4f}')
assert recommend()[0][0]=='Gravity'
assert np.isclose(cosine_similarity([1,2,3],[10,20,30]),1)
try: cosine_similarity([0,0],[1,2])
except ValueError: pass
else: raise AssertionError('Zero vector accepted')`;
const knnCode=`import numpy as np
from collections import Counter
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
class SimpleKNN:
    def __init__(self,k=5): self.k=k
    def fit(self,X,y):
        self.X_train=np.asarray(X,dtype=float);self.y_train=np.asarray(y)
        if self.X_train.ndim!=2 or len(self.X_train)!=len(self.y_train): raise ValueError('Invalid training shapes')
        if not 1<=self.k<=len(X): raise ValueError('Invalid K')
        return self
    def predict_one(self,x):
        x=np.asarray(x,dtype=float)
        if x.shape!=self.X_train.shape[1:]: raise ValueError('Invalid feature shape')
        distances=np.linalg.norm(self.X_train-x,axis=1)
        indices=np.argsort(distances,kind='stable')[:self.k]
        counts=Counter(self.y_train[indices])
        # Deterministic ties: highest vote count, then smallest label.
        return min(counts,key=lambda label:(-counts[label],label))
    def predict(self,X): return np.array([self.predict_one(x) for x in X])
digits=load_digits()
X_train,X_test,y_train,y_test=train_test_split(digits.data,digits.target,test_size=.2,random_state=42,stratify=digits.target)
model=SimpleKNN(k=5).fit(X_train,y_train)
accuracy=accuracy_score(y_test,model.predict(X_test))
print('Training/test shapes:',X_train.shape,X_test.shape)
print('Digit test accuracy:',round(accuracy,4))
assert X_train.shape[1]==64 and accuracy>.9
# Keep K=5 fixed here. Tune K using training-fold cross-validation, never this final test set.`;
const csharp=`using System;
public static class VectorMath
{
    public static double CosineSimilarity(ReadOnlySpan<float> a, ReadOnlySpan<float> b)
    {
        if (a.Length != b.Length) throw new ArgumentException("Vector dimensions must match");
        double dot=0, normA=0, normB=0;
        for (int i=0;i<a.Length;i++)
        {
            double x=a[i], y=b[i];
            if (!double.IsFinite(x) || !double.IsFinite(y)) throw new ArgumentException("Values must be finite");
            dot+=x*y; normA+=x*x; normB+=y*y;
        }
        if (normA==0 || normB==0) throw new ArgumentException("Zero vectors are invalid");
        return dot/(Math.Sqrt(normA)*Math.Sqrt(normB));
    }
}
public class Program
{
    public static void Main()
    {
        float[] query={10,5,9,1,10};
        float[] movie={9,4,7,4,10};
        Console.WriteLine($"Similarity: {VectorMath.CosineSimilarity(query,movie):F4}");
    }
}`;
const searchCode=`# Optional extension: first use downloads model weights from the model provider.
# After the model is cached, local encoding can run offline. No business files are uploaded by this code.
from sentence_transformers import SentenceTransformer
import numpy as np
model=SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2',device='cpu')
files=[('orders.csv','Customer purchases, product identifiers and order totals'),('stock.xlsx','Warehouse stock levels and reorder thresholds'),('visits.csv','Website visits and campaign sources'),('customers.xlsx','Customer profiles and purchase frequency')]
vectors=model.encode([description for _,description in files],normalize_embeddings=True)
query=model.encode(['Which files contain customer purchase information?'],normalize_embeddings=True)[0]
scores=vectors@query
for i in np.argsort(-scores)[:3]: print(files[i][0],float(scores[i]))`;
const html=`<p class="lede">AI Engineering Masterclass · November 28, 2026 · 55–60 minutes · Python + C#</p>
<p>Yesterday, Gradient Boosting built predictions through successive corrections. Today we ask whether a machine can predict without explicitly learning a parametric prediction function. KNN can store historical examples and look for similar ones when a query arrives. These ideas connect movie recommendations, image search, music discovery, semantic search, vector databases and RAG.</p>
<p>Study plan: 10 minutes visual intuition, 15 minutes vector mathematics, 25 minutes practical coding, and 10 minutes challenge and quiz. Examples use movies, shopping, games and Pocket Analyst.</p>
<h2>1. How does a machine understand similarity?</h2><p>After enjoying Interstellar, you might choose The Martian or Arrival ahead of Home Alone. A computer needs a numerical representation of those characteristics before it can compare them. The movie names themselves are not coordinates. Our features are deliberately hand-assigned teaching values, not streaming-platform data.</p>
<h2>2. Converting objects into vectors</h2><div class="tablewrap"><table><caption>Illustrative movie features, each scored from 0 to 10</caption><thead><tr><th>Movie</th><th>Sci-fi</th><th>Action</th><th>Emotion</th><th>Comedy</th><th>Space</th></tr></thead><tbody><tr><td>Interstellar</td><td>10</td><td>5</td><td>9</td><td>1</td><td>10</td></tr><tr><td>The Martian</td><td>9</td><td>4</td><td>7</td><td>4</td><td>10</td></tr><tr><td>Arrival</td><td>10</td><td>2</td><td>9</td><td>1</td><td>3</td></tr><tr><td>Inception</td><td>9</td><td>9</td><td>6</td><td>1</td><td>0</td></tr><tr><td>Home Alone</td><td>0</td><td>3</td><td>5</td><td>10</td><td>0</td></tr></tbody></table></div><p>Interstellar is A=[10,5,9,1,10] and The Martian is B=[9,4,7,4,10]. Both have five dimensions. Learned embedding models automate representation and may produce hundreds or thousands of dimensions. Individual dimensions generally lack simple human-readable names.</p>
<h2>3. K-Nearest Neighbors</h2><p>Estimate a house price from comparable nearby houses: store examples, calculate distances, select K neighbors, then average their prices. For classification, vote over labels; for search, return the items. Basic KNN is a lazy learner: most numerical work happens at query time rather than in a parametric training stage.</p><div class="study-flow"><div class="flowbox">New input and features</div><div class="flowbox">Distance to stored examples</div><div class="flowbox">K nearest: vote, average or retrieve</div></div><div data-simulator="knn"></div><p>Change K without moving the unknown point. The prediction can change even with identical training data. The displayed vote share is not a calibrated probability.</p>
<h2>4. Mathematics behind similarity</h2><p><b>Euclidean:</b> d(A,B)=√Σ(Aᵢ−Bᵢ)². Between (1,2) and (5,5), distance is √(16+9)=5. This is straight-line separation, such as between game characters.</p><p><b>Manhattan:</b> d(A,B)=Σ|Aᵢ−Bᵢ|. The same points are 4+3=7 city blocks apart.</p><p><b>Cosine:</b> cos(θ)=(A·B)/(‖A‖‖B‖), with A·B=ΣAᵢBᵢ and ‖A‖=√ΣAᵢ². Both vectors must be nonzero. Cosine compares direction; dot product also depends on magnitude. For [1,2,3] and [2,4,6], the dot product is 28 and cosine is 1.</p><div data-simulator="cosine"></div><p>At 0°, 30°, 60°, 90° and 180°, cosine is 1, approximately 0.866, 0.5, 0 and −1. Changing only positive magnitude preserves cosine while changing Euclidean distance. Those values do not define universal relevance thresholds for text retrieval.</p><p>For unit-normalized vectors, dot product equals cosine and squared Euclidean distance equals 2−2cos(θ), so the nearest-neighbor ranking agrees. Normalize only in a way compatible with the embedding model and task.</p>
<h2>5. Movie similarity and a personal recommendation profile</h2><p>The mathematics can compare films, songs, products, documents or customer profiles. The ranking below is calculated directly from the teaching vectors. It replaces the inconsistent rounded illustration scores in the pasted lesson with live calculations.</p><div data-simulator="movies"></div>
<h2>6. Feature scaling</h2><p>Compare cars A=(5 years,60000 miles,25000 dollars), B=(6,65000,26000) and C=(10,60100,25100). A-to-B squared-distance contributions are 1 for age, 25,000,000 for mileage and 1,000,000 for price. Units can dominate a metric even when age matters.</p><p>Min-max scaling uses (x−min)/(max−min). Standardization uses z=(x−μ)/σ. Fit either policy on training data only; apply those fitted values unchanged to held-out data. Scaling controls geometry but does not decide business importance, which may require explicit weights or a learned metric.</p><pre><code>from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)</code></pre>
<h2>7. Python lab: movie recommendation</h2><p>Run the movie lab below. It needs NumPy and no LLM, API, GPU or training loop. It excludes the query movie from its own recommendation list, validates dimensions and rejects zero vectors. A commercial recommender additionally uses behavior, collaborative signals, diversity and freshness.</p><div data-day16-lab="movies"></div>
<h2>8. Python lab: KNN from scratch</h2><p>The built-in digits dataset has 1,797 labeled 8×8 grayscale images, each flattened into 64 features. The repaired complete implementation uses vectorized distances, stable sorting and an explicit tie rule. Keep K fixed for this final test; select alternative K values using training-fold validation.</p><div data-day16-lab="digits"></div><p>Report the observed test accuracy and dataset split. A basic KNN classifier can work well on this small dataset without a deep network; more complex visual tasks often need learned representations.</p>
<h2>9. Choosing K: bias and variance</h2><p>Small K is sensitive to local patterns and individual noise, often giving lower bias and higher variance. Larger K smooths neighborhoods, often giving higher bias and lower variance. There is no universally best value. Feature representation, metric, weighting and validation all matter.</p>
<h2>10. Visual search architecture</h2><div class="study-flow"><div class="flowbox">Camera image and preprocessing</div><div class="flowbox">Image encoder and query embedding</div><div class="flowbox">Catalog vector index</div><div class="flowbox">Metadata filters and reranking</div></div><p>Different angles of the same shoe can have very different pixels. An image encoder learns useful representations; the search algorithm retrieves nearby representations. These solve different problems. This is a conceptual architecture, not a description of Google's proprietary implementation.</p>
<h2>11. Connection to RAG and Pocket Analyst</h2><p>For “How can I reduce ASP.NET Core startup time?”, an encoder produces a query vector, retrieval finds candidate technical documents, and reranking or context assembly chooses evidence for the LLM. KNN classification returns a label through neighbor voting; vector retrieval returns ranked documents and does not require class labels.</p><p>Similarity alone does not establish factuality, authorization or answer sufficiency. Production RAG also needs keyword retrieval, metadata filters, tenant controls, citations, no-answer behavior and defenses against instructions embedded in retrieved text.</p>
<h2>12. Why vector infrastructure exists</h2><p>Exhaustive search over N vectors with d dimensions performs work proportional to Nd. One million 768-dimensional FP32 vectors occupy 3.072 decimal GB before graph indexes, metadata, replicas and runtime overhead. Precision reductions can affect retrieval quality.</p><div data-simulator="storage"></div><p>Exact search compares all vectors. Approximate methods such as HNSW navigate an index and can reduce latency while missing some exact neighbors. Index construction and extra memory are part of the tradeoff. NumPy is suitable for small exact search; FAISS, pgvector, Qdrant and Azure AI Search have different integration and operating requirements. Select using measured recall, latency, filters, updates, memory and operational cost.</p>
<h2>13. C# cosine implementation</h2><p>The same numerical kernel works inside ASP.NET Core, a desktop app or .NET MAUI. The provided C# program validates dimensions, zero norms and finite values. Save it as Program.cs in a .NET console project and run <code>dotnet run</code>. Pre-normalization, SIMD, batching and specialized indexes are possible optimizations after correctness is established.</p><div data-day16-lab="csharp"></div>
<h2>14. Mini challenge: local file discovery</h2><p>For Pocket Analyst, represent 100 synthetic CSV and Excel file descriptions, accept natural-language queries, return the top three candidate files and run encoding on CPU. The optional sentence-transformers example downloads model weights on first use, then performs local encoding; the code sends no business files to a cloud inference API. Test with synthetic descriptions before using real data.</p><div data-day16-lab="search"></div><p>Evaluate ten queries against manually labeled file relevance. Record Recall@3, P50 and P95 query latency, and peak memory. Include an exact-filename query and an unsupported query.</p>
<h2>15. Interview preparation</h2><details><summary>Why scaling? Why cosine?</summary><p>Raw units can dominate distance. Scaling changes geometry; weights express additional priorities. Cosine is invariant to positive magnitude scaling and can match the assumptions of a suitable embedding model.</p></details><details><summary>Why is basic KNN expensive at inference?</summary><p>Exhaustive prediction compares each query with stored examples, approximately O(Nd), rather than applying a small fixed parameter set.</p></details><details><summary>What is the curse of dimensionality?</summary><p>In many high-dimensional distributions, data becomes sparse and distances become less discriminative. Appropriate representations, metrics and dimensionality reduction can help; increasing dimensions is not an automatic improvement.</p></details><details><summary>Why HNSW?</summary><p>Its graph index can reduce query work at the cost of index construction, memory and potentially lower exact-neighbor recall. Measure Recall@K against an exact reference under the intended filters.</p></details>
<h2>16. Three-question quiz</h2><p>The graded quiz appears below, with the original three questions and explanations.</p>
<h2>17. Measurable checkpoint</h2><p>Use the seven checkboxes below to record demonstrated skills. Quiz grading and viewing a lesson never automatically mark the lesson complete.</p>
<h2>18. Harder extension: a lightweight vector database</h2><div class="study-flow"><div class="flowbox">ASP.NET Core API</div><div class="flowbox">Local embedding model</div><div class="flowbox">Vector storage and SQLite metadata</div><div class="flowbox">Permission-filtered results and Angular UI</div></div><p>Support insertion, deletion and search for at least 10,000 vectors; cosine similarity; metadata filters; P50/P95 latency; peak memory; and exact-versus-approximate Recall@10. Require zero unauthorized results even when a forbidden document has the highest similarity. Verify deleted documents disappear from both metadata and vector search.</p><p>Roadmap: Days 1–3 Python and numerical computing; 4–7 mathematics and statistics; 8–9 data preparation; 10–12 regression and optimization; 13–15 trees and ensembles; 16 similarity; 17 clustering; 18 PCA. Neural networks, Transformers, RAG, agents, MCP, MLOps and edge AI remain later topics in the original conversation sequence. This roadmap is content sequencing, not a record of user completion.</p>`;
module.exports={html,movieCode,knnCode,csharp,searchCode};

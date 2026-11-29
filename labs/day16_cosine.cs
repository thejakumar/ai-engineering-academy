using System;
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
}

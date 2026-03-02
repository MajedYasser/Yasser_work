import csv
import re
import numpy as np
import pickle


def read_articles(csv_path):
    """Read articles from a CSV file and return a list of dicts with keys id, title, content."""
    articles = []
    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # ensure id is int
            row['id'] = int(row['id'])
            articles.append(row)
    return articles


def clean_content(text):
    """Lowercase, remove punctuation/digits, and tokenize the input string."""
    # convert to lowercase
    text = text.lower()
    # remove punctuation and digits
    text = re.sub(r"[\d]", "", text)
    # remove punctuation
    text = re.sub(r"[^a-z\s]", "", text)
    # tokenize by whitespace
    tokens = text.split()
    return tokens


def build_vocabulary(articles):
    """Return a sorted list of unique words from all articles."""
    vocab = set()
    for art in articles:
        tokens = clean_content(art['content'])
        vocab.update(tokens)
    # sort to have deterministic order
    return sorted(vocab)


def build_vectors(articles, vocabulary):
    """Given articles list and vocabulary, return a numpy array (n_articles, vocab_size)
    with 1 if word is present in article, 0 otherwise."""
    vocab_index = {w: i for i, w in enumerate(vocabulary)}
    n = len(articles)
    m = len(vocabulary)
    mat = np.zeros((n, m), dtype=int)
    for i, art in enumerate(articles):
        tokens = set(clean_content(art['content']))
        for tok in tokens:
            if tok in vocab_index:
                mat[i, vocab_index[tok]] = 1
    return mat


def cosine_similarity_matrix(vectors):
    """Compute cosine similarity matrix using numpy operations."""
    # vectors shape (n, m)
    # compute dot product
    dot = vectors.dot(vectors.T)
    norms = np.linalg.norm(vectors, axis=1)
    # avoid division by zero
    norms[norms == 0] = 1
    sim = dot / (norms[:, None] * norms[None, :])
    return sim


def save_similarity_matrix(matrix, output_path):
    with open(output_path, 'wb') as f:
        pickle.dump(matrix, f)


def load_similarity_matrix(output_path):
    with open(output_path, 'rb') as f:
        return pickle.load(f)


def most_similar_titles(article_id, articles, sim_matrix, top_k=3):
    """Return titles of top_k articles most similar to the given article_id (excluding itself)."""
    # build map from id to index
    id_to_index = {art['id']: idx for idx, art in enumerate(articles)}
    if article_id not in id_to_index:
        raise ValueError(f"Article id {article_id} not found")
    idx = id_to_index[article_id]
    sims = sim_matrix[idx]
    # exclude itself
    sims[idx] = -1
    # get top indices
    top_indices = np.argsort(-sims)[:top_k]
    titles = [articles[i]['title'] for i in top_indices]
    return titles


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Article similarity computation")
    parser.add_argument('--csv', default='articles.csv', help='Path to articles CSV')
    parser.add_argument('--output', default='similarities.pkl', help='Output pickle file')
    args = parser.parse_args()

    articles = read_articles(args.csv)
    vocabulary = build_vocabulary(articles)
    vectors = build_vectors(articles, vocabulary)
    sim = cosine_similarity_matrix(vectors)
    save_similarity_matrix(sim, args.output)

    # example of usage
    if len(articles) >= 1:
        try:
            x = int(input('enter the id of the article to get the top 3 similar articles: '))
            print(f"the top 3 articles, similar to article {x}:", most_similar_titles(x, articles, sim, top_k=3))
        except Exception:
            pass

if __name__ == '__main__':
    while(True):
        main()

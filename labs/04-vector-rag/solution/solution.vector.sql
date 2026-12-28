-- Reference solution for lab 4.
CREATE TABLE rag.kb_docs (
  id INT UNSIGNED PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  body TEXT NOT NULL,
  embedding VECTOR(4) NOT NULL,
  VECTOR INDEX vx_kb_embedding (embedding) M=8 DISTANCE=cosine
) ENGINE=InnoDB;
INSERT INTO rag.kb_docs (id, title, body, embedding)
SELECT id, title, body, VEC_FromText(emb_json) FROM rag.kb_source;

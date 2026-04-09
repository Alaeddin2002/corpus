import corpora
import json
import logging


corpus = corpora.Corpus()


def load_from_collection(filepath):
    with open(filepath) as fp:
        jsonl = list(fp)

    count = 0
    for entry in jsonl:
        contents = json.loads(entry)

        corpus.create_document(contents["id"], contents["contents"],
                               contents["tags"])
        count += 1

    logging.info(f"Added {count} documents to the corpus")


def display_collection(filepath):
    load_from_collection(filepath)
    for doc in corpus.docs:
        print(doc)

import logging

from algoliasearch.search.client import SearchClientSync

from audiobot import settings

ALGOLIA = settings.Algolia()

logger = logging.getLogger('index')
logger.setLevel(logging.INFO)


def _index() -> SearchClientSync:
    return SearchClientSync(ALGOLIA.app, ALGOLIA.token)


def save(uri: str, text: str) -> object:
    logger.info('Saving: %s', uri)
    client = _index()
    data = {'objectID': uri, 'text': text}
    result = client.save_object(ALGOLIA.index, data).to_dict()
    logger.info('Saved: %s', uri)
    return result


def search(text: str) -> object:
    logger.info('Searching: %s', text)
    client = _index()
    hits = client.search_single_index(
        ALGOLIA.index, {'query': text}
    ).to_dict()
    logger.info('Searched: %s', text)
    return hits

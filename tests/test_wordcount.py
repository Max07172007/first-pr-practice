from wordcount import count_words


def test_counts_simple_sentence():
    assert count_words("hello world") == 2


def test_counts_single_word():
    assert count_words("hello") == 1


def test_counts_empty_string():
    assert count_words("") == 0

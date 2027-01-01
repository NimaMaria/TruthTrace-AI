from url.extract import extract_content


def test_extract_article_content():
    html = """
    <html>
        <head><title>Test Article</title></head>
        <body>
            <nav>Home About Contact</nav>
            <article>
                <h1>Artificial Intelligence</h1>
                <p>Artificial Intelligence is transforming the world.</p>
                <p>It is used in healthcare, education and technology.</p>
            </article>
            <footer>Copyright 2027</footer>
        </body>
    </html>
    """

    result = extract_content(html)

    assert isinstance(result, str)
    assert "Artificial Intelligence" in result
    assert "transforming the world" in result


def test_empty_html():
    try:
        extract_content("")
        assert False, "Expected ValueError"
    except ValueError:
        assert True
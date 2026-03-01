from django import template
import re

register = template.Library()

@register.filter
def youtube_embed_url(value):
    """
    Converts YouTube watch URL to embed URL
    Example: https://www.youtube.com/watch?v=abc123 -> https://www.youtube.com/embed/abc123
    """
    match = re.search(r'(?:v=|youtu\.be/)([\w-]+)', value)
    if match:
        return f"https://www.youtube.com/embed/{match.group(1)}"
    return value
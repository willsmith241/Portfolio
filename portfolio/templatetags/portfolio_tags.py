from django import template
import re

register = template.Library()

@register.filter
def youtube_embed_url(url):
    """
    Converts YouTube URL to embed URL
    """
    youtube_regex = r'(https?://)?(www\.)?(youtube|youtu|youtube-nocookie)\.(com|be)/(watch\?v=|embed/|v/|.+\?v=)?([^&=%\?]{11})'
    match = re.match(youtube_regex, url)
    
    if match:
        video_id = match.group(6)
        return f'https://www.youtube.com/embed/{video_id}'
    return url

@register.filter
def vimeo_embed_url(url):
    """
    Converts Vimeo URL to embed URL
    """
    vimeo_regex = r'(https?://)?(www\.)?(vimeo\.com/)?(\d+)'
    match = re.match(vimeo_regex, url)
    
    if match:
        video_id = match.group(4)
        return f'https://player.vimeo.com/video/{video_id}'
    return url

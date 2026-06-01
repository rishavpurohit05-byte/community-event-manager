from django import template

register = template.Library()

UNSPLASH_PHOTOS = {
    'technology': [
        'https://images.unsplash.com/photo-1519389950473-47ba0277781c?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800&h=400&fit=crop',
    ],
    'business': [
        'https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1542744173-8e7e53415bb0?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1559136555-9303baea8ebd?w=800&h=400&fit=crop',
    ],
    'health-wellness': [
        'https://images.unsplash.com/photo-1518310383802-640c2de311b2?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&h=400&fit=crop',
    ],
    'arts-culture': [
        'https://images.unsplash.com/photo-1460661419201-fd4cecdf8a8b?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1531913764164-f85c38e9c5e0?w=800&h=400&fit=crop',
    ],
    'education': [
        'https://images.unsplash.com/photo-1524178232363-1fb2b4b5a5b5?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=800&h=400&fit=crop',
        'https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=800&h=400&fit=crop',
    ],
}

DEFAULT_PHOTOS = [
    'https://images.unsplash.com/photo-1505373877841-8d25f7d46678?w=800&h=400&fit=crop',
    'https://images.unsplash.com/photo-1511578314322-379afb476865?w=800&h=400&fit=crop',
    'https://images.unsplash.com/photo-1475721027785-f74eccf877e2?w=800&h=400&fit=crop',
]


@register.simple_tag
def event_image(event):
    """Returns an appropriate Unsplash image URL for the given event."""
    if event.banner:
        return event.banner.url

    category_slug = event.category.slug if event.category else ''

    photos = UNSPLASH_PHOTOS.get(category_slug, DEFAULT_PHOTOS)

    idx = hash(event.slug or event.id) % len(photos)
    return photos[idx]


@register.simple_tag
def speaker_image(speaker):
    """Returns an appropriate image URL for the given speaker."""
    if speaker.photo:
        return speaker.photo.url
    return None


SPEAKER_PHOTOS = [
    'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=200&h=200&fit=crop',
    'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=200&h=200&fit=crop',
    'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200&h=200&fit=crop',
    'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=200&h=200&fit=crop',
    'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200&h=200&fit=crop',
    'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&h=200&fit=crop',
]


@register.simple_tag
def speaker_photo_url(speaker):
    if speaker.photo:
        return speaker.photo.url
    idx = hash(speaker.name or speaker.id) % len(SPEAKER_PHOTOS)
    return SPEAKER_PHOTOS[idx]

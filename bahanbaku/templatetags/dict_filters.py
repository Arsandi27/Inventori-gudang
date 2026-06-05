from django import template
register = template.Library()

@register.filter
def dictkey(value, arg):
    try:
        return value.get(arg)
    except AttributeError:
        return None

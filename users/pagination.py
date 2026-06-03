from urllib.parse import urlencode

from django.core.paginator import Paginator


PAGE_SIZE = 12


def paginate_queryset(request, queryset, page_param="page"):
    paginator = Paginator(queryset, PAGE_SIZE)
    page_number = request.GET.get(page_param, 1)
    page_obj = paginator.get_page(page_number)
    query_dict = request.GET.copy()
    if page_param in query_dict:
        query_dict.pop(page_param)
    query_prefix = ""
    if query_dict:
        query_prefix = urlencode(query_dict) + "&"
    return page_obj, query_prefix

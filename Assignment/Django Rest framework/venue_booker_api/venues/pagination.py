from rest_framework.pagination import (
    CursorPagination,
    LimitOffsetPagination,
    PageNumberPagination,
)


class VenueFeedPagination(CursorPagination):
    page_size = 4
    ordering = "-created_at"


class VenueLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 20

    def paginate_queryset(self, queryset, request, view=None):
        # Keep the earlier page-number examples working when `page` is used
        # by itself. Limit and offset requests use this class's normal behavior.
        self.page_number_pagination = None
        if "page" in request.query_params and not any(
            key in request.query_params for key in ("limit", "offset")
        ):
            self.page_number_pagination = PageNumberPagination()
            return self.page_number_pagination.paginate_queryset(
                queryset, request, view
            )
        return super().paginate_queryset(queryset, request, view)

    def get_paginated_response(self, data):
        if self.page_number_pagination is not None:
            return self.page_number_pagination.get_paginated_response(data)
        return super().get_paginated_response(data)

from django.core.mail import EmailMultiAlternatives, get_connection
from django.utils.html import escape

from listings.models import PG


def send_digest(recipients):
    """Send each recipient an HTML digest of the three newest PG listings."""
    pgs = PG.objects.order_by('-id')[:3]

    if pgs:
        listings = ''.join(
            '<li><strong>{}</strong> - {}, INR {} per month, {} beds available</li>'.format(
                escape(pg.name),
                escape(str(pg.locality)),
                pg.monthly_rent,
                pg.available_beds,
            )
            for pg in pgs
        )
        html_body = '<h1>Latest StayFinder listings</h1><ul>{}</ul>'.format(listings)
        text_body = '\n'.join(
            '{} - {}, INR {} per month, {} beds available'.format(
                pg.name, pg.locality, pg.monthly_rent, pg.available_beds
            )
            for pg in pgs
        )
    else:
        html_body = '<h1>Latest StayFinder listings</h1><p>No PG listings are available yet.</p>'
        text_body = 'No PG listings are available yet.'

    connection = get_connection()
    try:
        connection.open()
        for recipient in recipients:
            email = EmailMultiAlternatives(
                subject='StayFinder latest PG listings',
                body=text_body,
                from_email=None,
                to=[recipient],
                connection=connection,
            )
            email.attach_alternative(html_body, 'text/html')
            email.send()
    finally:
        connection.close()

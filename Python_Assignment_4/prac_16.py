"""
Practical 16: Paytm Payment Integration in Doctor Finder
"""

# pip install requests

import hashlib
import json
import requests

MERCHANT_KEY = "YOUR_MERCHANT_KEY"
MERCHANT_ID  = "YOUR_MERCHANT_ID"
PAYTM_HOST   = "https://securegw-stage.paytm.in"  # staging

# ---- doctor/views.py ----
from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

def initiate_payment(request):
    if request.method == 'POST':
        amount    = request.POST.get('amount', '500.00')
        order_id  = 'ORD_' + request.POST.get('order_id', '001')
        cust_id   = str(request.user.id) if request.user.is_authenticated else 'GUEST001'

        params = {
            'MID':              MERCHANT_ID,
            'WEBSITE':          'WEBSTAGING',
            'INDUSTRY_TYPE_ID': 'Retail',
            'CHANNEL_ID':       'WEB',
            'ORDER_ID':         order_id,
            'CUST_ID':          cust_id,
            'TXN_AMOUNT':       amount,
            'CALLBACK_URL':     'http://127.0.0.1:8000/payment/callback/',
            'EMAIL':            request.POST.get('email', ''),
            'MOBILE_NO':        request.POST.get('phone', ''),
        }
        # In production use official Paytm SDK for checksum
        checksum = hashlib.sha256(
            (json.dumps(params) + MERCHANT_KEY).encode()
        ).hexdigest()
        params['CHECKSUMHASH'] = checksum

        return render(request, 'doctor/redirect_to_paytm.html', {
            'params': params,
            'paytm_url': f"{PAYTM_HOST}/order/process",
        })
    return render(request, 'doctor/payment_form.html')

@csrf_exempt
def payment_callback(request):
    if request.method == 'POST':
        status   = request.POST.get('STATUS')
        order_id = request.POST.get('ORDERID')
        txn_id   = request.POST.get('TXNID')
        if status == 'TXN_SUCCESS':
            return render(request, 'doctor/payment_success.html',
                          {'txn_id': txn_id, 'order_id': order_id})
        return render(request, 'doctor/payment_failure.html')

# ---- templates/doctor/redirect_to_paytm.html ----
REDIRECT_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Redirecting to Paytm...</title></head>
<body onload="document.forms[0].submit()">
    <p>Redirecting to Paytm payment gateway...</p>
    <form method="POST" action="{{ paytm_url }}">
        {% for key, value in params.items %}
        <input type="hidden" name="{{ key }}" value="{{ value }}">
        {% endfor %}
    </form>
</body>
</html>
"""

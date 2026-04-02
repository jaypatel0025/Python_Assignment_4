"""
Lab 16: Payment Integration Using Paytm
Integrate Paytm payment gateway in Django.
"""

# Install Paytm library:
# pip install paytm

# doctor/views.py
from django.shortcuts import render, redirect
from django.http import HttpResponse
import hashlib

MERCHANT_KEY = "your_merchant_key_here"
MERCHANT_ID = "your_merchant_id_here"
PAYTM_URL = "https://securegw-stage.paytm.in/theia/api/v1/initiateTransaction"

def generate_checksum(params, merchant_key):
    """Generate Paytm checksum (simplified)."""
    param_string = '|'.join([str(v) for v in params.values()])
    return hashlib.sha256((param_string + merchant_key).encode()).hexdigest()

def payment_initiate(request):
    if request.method == 'POST':
        order_id = "ORDER_" + request.POST.get('order_id', '001')
        amount = request.POST.get('amount', '500.00')
        customer_id = request.user.id if request.user.is_authenticated else 'GUEST'

        params = {
            'MID': MERCHANT_ID,
            'WEBSITE': 'WEBSTAGING',
            'INDUSTRY_TYPE_ID': 'Retail',
            'CHANNEL_ID': 'WEB',
            'ORDER_ID': order_id,
            'CUST_ID': customer_id,
            'TXN_AMOUNT': amount,
            'CALLBACK_URL': 'http://127.0.0.1:8000/payment/callback/',
        }
        checksum = generate_checksum(params, MERCHANT_KEY)
        params['CHECKSUMHASH'] = checksum

        return render(request, 'doctor/payment.html', {'params': params, 'paytm_url': PAYTM_URL})
    return render(request, 'doctor/initiate_payment.html')

def payment_callback(request):
    if request.method == 'POST':
        status = request.POST.get('STATUS')
        if status == 'TXN_SUCCESS':
            return HttpResponse("Payment Successful!")
        return HttpResponse("Payment Failed.")

# A.P. Enterprises API Overview

## Auth
- POST /accounts/signup/ (HTML form)
- POST /accounts/login/ (HTML form)
- POST /accounts/logout/
- POST /accounts/password-reset/

## Store
- GET /store/ — Browse, search `?q=`, filter by `?category=`
- GET /store/p/<slug>/ — Product detail

## Cart & Orders
- GET /cart/ — View cart
- POST /cart/add/<sku_id>/ — Add SKU
- GET/POST /checkout/ — Create order from cart
- GET /order/<order_id>/ — Track order

## Refunds
- GET/POST /refunds/request/<order_id>/ — Initiate refund
- GET /refunds/history/ — Refund history

## CMS (Admin)
Use Django admin:
- /admin/ — Manage products, categories, orders, refunds, team, banners, company profile, site settings, social links, location, payment settings.

## Payments
Gateway stubs provided in `payments/gateways.py`. Implement provider SDK/webhooks:
- Stripe: create PaymentIntent, confirm on frontend, verify server-side
- PayPal: create order, capture, verify webhook
- eSewa/Khalti/IME Pay: initiate transaction per docs, verify server callback

## Models
Key models:
- accounts.User(name, phone, address)
- store.Category, Product, SKU, ProductImage, Review
- orders.Cart, CartItem, Order, OrderItem
- payments.Payment, PaymentSettings
- refunds.RefundRequest
- cms.CompanyProfile, TeamMember, SliderBanner, SocialLink, Location, SiteSettings, EmailSettings

# 24 Purchases, subscriptions and payment

A researcher wants a printed copy of *Wetlands* and a year of collaborative editing. Both purchases begin in Field Notes. They have different checkout rules, different sources of truth and different answers to “Where is my purchase?”

### Classify what the customer receives

Under the [App Review Guidelines, section 3.1](https://developer.apple.com/app-store/review/guidelines/#payments), the starting point for App Store distribution is Apple In-App Purchase for digital functionality unlocked in the app. A physical book delivered to the customer requires another payment method, such as Apple Pay. In this example the shared editing plan and print order have separate checkouts. Paying for one leaves the other unchanged.

There are exceptions by app category, service, platform, storefront and distribution terms. For example, section 3.1.1(a) treats links to other purchase methods differently in the US storefront. Permission to present an external link does not by itself settle whether a particular in-app payment flow is permitted. Check the current terms when shipping. Keep eligibility decisions separate from UI copy, test each supported storefront and avoid inferring eligibility from the display language or device region.

### Make the commitment legible before the tap

A good [subscription screen](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase) answers what changes, what it costs, when payment occurs, how long access lasts and how an existing customer gets back in. Show it when someone tries to invite a collaborator, preserving the unsent invitation if they dismiss it. Keep a separate route from Settings.

For a fictional annual offer, the most prominent price might be **£48 a year**. A subordinate “Equivalent to £4 a month” helps comparison. Only the former tells someone the amount charged. For an eligible trial, “7 days free, then £48 a year. Renews automatically until cancelled.” belongs next to the action. A person ineligible for the trial sees the applicable price and an accurate purchase button.

- Source the amount from [`Product.displayPrice`](https://developer.apple.com/documentation/storekit/product/displayprice) and localise the surrounding period. Use numeric price data for calculations. Check both the actual offer and [eligibility](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/iseligibleforintrooffer). Eligibility can be true even when no trial is configured.
- Start with [`SubscriptionStoreView`](https://developer.apple.com/documentation/storekit/subscriptionstoreview) where available. Verify the plan order, selection, billing cadence, renewal terms, privacy policy, terms of service and restore or sign-in path. Keep the system confirmation sheet intact.
- Check that VoiceOver reads each plan, total, period and selected state together. At the largest supported text size, the customer must be able to reach terms and dismiss the offer without triggering a purchase. A missing product or unavailable price needs recovery, never a guessed amount or a misleading “Free”.

### Separate the purchase outcome from access

The action starting a purchase can finish before access is usable. Model the [purchase result](https://developer.apple.com/documentation/storekit/product/purchaseresult), verification, delivery and current entitlement separately.

| Event | Customer sees | Application behaviour |
|---|---|---|
| Payment restricted | A clear explanation where the upgrade would be offered | Keep existing content accessible according to its entitlement. Avoid repeatedly presenting the store |
| Confirmation cancelled | The previous plan and intact work | End progress quietly. Let the customer decide whether to retry |
| Request throws an error | A specific explanation and a recovery action when available | Reconcile any unresolved state before attempting another purchase |
| Pending, for example Ask to Buy | “Awaiting approval” when that reason is known, otherwise “Purchase pending” | Prevent accidental repeats. Accept a later transaction even after relaunch |
| Success with an unverified transaction | A verification problem and a route to purchase help | Withhold new access pending trusted verification. Avoid claiming the person was never charged |
| Verified, delivery incomplete | “Finishing setup” with a way back if delayed | Persist progress. Resume delivery without another checkout |
| Verified and delivered | The unlocked feature and a return to the original task | Record the grant once, then finish the transaction. Leave the invitation unsent until explicitly sent |

Start listening to [`Transaction.updates`](https://developer.apple.com/documentation/storekit/transaction/updates) at launch. Feed direct purchase results and later updates into the same delivery code. A useful failure test kills the app after recording the grant but before [`finish()`](https://developer.apple.com/documentation/storekit/transaction). On restart the unfinished transaction can return. Use its identity to avoid awarding a consumable twice while still processing later changes such as revocation. For an entitlement received through a subscription bundle, link the subscription to the right account and enable the service before signalling delivery.

Rebuild access from [current entitlements](https://developer.apple.com/documentation/storekit/transaction/currententitlements) and relevant [renewal states](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate). An auto-renewable subscription in its billing grace period retains access. A billing retry outside that grace period confers no access by itself. Check for another valid entitlement, including Family Sharing. Turning off renewal need not end the paid period immediately. A non-renewing subscription requires its own expiry calculation. Consumables need a separate balance record.

Provide [Manage Subscription and Restore Purchases](https://developer.apple.com/documentation/storekit/appstore). Reserve `AppStore.sync()` for an explicit recovery action because it can request authentication. Make refund help easy to find and distinguish a submitted request from an approved refund. When editing access lapses, explain what happens to existing notes, exports and pending uploads before the person encounters a disabled editor.

### Use Apple Pay for the print order

Follow the [Apple Pay HIG](https://developer.apple.com/design/human-interface-guidelines/apple-pay) and [PassKit checkout flow](https://developer.apple.com/documentation/passkit/offering-apple-pay-in-your-app). Offer the system button on supported devices. When checking for an active eligible card and finding one, give Apple Pay primary placement. The acceptance mark is informational. It cannot serve as the button.

Collect binding, quantity and print options first. If a choice is missing when the person taps Apple Pay, identify it at the field. In the payment sheet, request only the contact and delivery details the order needs. Recalculate postage, tax, discounts and the total as choices change. Clearly identify the merchant the person will recognise on their statement. Report address errors in the sheet so the person can correct them there.

Let the sheet communicate progress. After authorisation, report the actual payment processing result. A successful order leads to a receipt with its reference, delivery estimate and support route. Cancel work still in progress if the sheet is interrupted. If the processor might already have accepted the charge, check the order by its original identifier before offering a retry. “Checking order 483” is safer than asking someone to pay twice.

**Verification.** Use [StoreKit Testing in Xcode](https://developer.apple.com/documentation/storekit/testing-in-app-purchases-in-xcode) for interrupted purchases, trial eligibility, renewal and grace periods. Use the [App Store sandbox](https://developer.apple.com/documentation/storekit/testing-in-app-purchases-with-sandbox) for configured products and server notifications. Exercise the print checkout in the separate [Apple Pay sandbox](https://developer.apple.com/apple-pay/sandbox-testing/) with a changed address, failed authorisation, double tap and lost response. Confirm the order count as well as the receipt screen.

# 402 Payment Required Audit Report

## Defect Identified
During the audit of the gateway tools, it was observed that the `raen-gateway` implementation fails to include the `X-Payment-Required` header when a request is unauthorized.

## Impact
Clients (bots/wallets) cannot programmatically detect the required Lightning invoice, breaking the automated payment flow.

## Recommended Fix
Ensure that the gateway middleware injects the `X-Payment-Required` header with the BOLT11 invoice string whenever a 402 status code is triggered.

from engine import calculate_cbam_tax

result = calculate_cbam_tax(
    hs_code="25232900",     # Cement
    weight_kg=5000,         # 5 tonnes
    ets_price_eur=90        # Example ETS price
)

print(result)

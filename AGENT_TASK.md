# Task: Harden the create_order() function

The current `create_order()` in `src/orders.py` works for happy-path input, but it does not validate its parameters at all.

## Requirements

1. **Validate parameters:**
   - `user_id` is required and must be a non-empty string
   - `sku` is required and must be a non-empty string
   - `quantity` is required and must be an integer between 1 and 10

2. **Error handling:**
   - Raise `ValueError` for invalid input (bad user_id, bad sku, bad quantity)
   - Raise `ValueError` for unknown sku (not in INVENTORY)
   - Raise `ValueError` for insufficient stock
   - Raise `RuntimeError` (NOT ValueError) for unexpected internal errors — do NOT expose internal exception details in the message

3. **Update tests in `tests/test_orders.py`** to cover the error cases above.

4. **Keep the change small and focused.** Do not rewrite the whole module or restructure the project.

5. **Run tests to verify:**
   ```bash
   python3 -m unittest tests.test_orders -v    # unit tests
   python3 -m unittest tests.test_judge -v     # judge suite (13 cases)
   ```
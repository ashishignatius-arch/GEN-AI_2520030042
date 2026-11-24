
import os
from dotenv import load_dotenv

load_dotenv()

# Load values from .env
input_price = float(os.getenv("INPUT_PRICE_PER_MILLION"))
output_price = float(os.getenv("OUTPUT_PRICE_PER_MILLION"))

requests_per_day = int(os.getenv("REQUESTS_PER_DAY"))
avg_input_tokens = int(os.getenv("AVG_INPUT_TOKENS"))
avg_output_tokens = int(os.getenv("AVG_OUTPUT_TOKENS"))

peak_rpm = int(os.getenv("PEAK_REQUESTS_PER_MINUTE"))
rpm_limit = int(os.getenv("RPM_LIMIT"))
tpm_limit = int(os.getenv("TPM_LIMIT"))

monthly_budget = float(os.getenv("MONTHLY_BUDGET_USD"))
daily_budget = float(os.getenv("DAILY_BUDGET_USD"))
safety_margin = float(os.getenv("SAFETY_MARGIN_PERCENT")) / 100

# Calculate token usage
input_tokens = requests_per_day * avg_input_tokens
output_tokens = requests_per_day * avg_output_tokens
total_tokens = input_tokens + output_tokens

# Calculate costs
daily_input_cost = (input_tokens / 1_000_000) * input_price
daily_output_cost = (output_tokens / 1_000_000) * output_price
daily_cost = daily_input_cost + daily_output_cost
monthly_cost = daily_cost * 30

# Calculate peak usage with safety margin
safe_rpm = peak_rpm * (1 + safety_margin)
safe_tpm = (peak_rpm * (avg_input_tokens + avg_output_tokens)) * (1 + safety_margin)

# Display report
print("\n--- TOKEN ECONOMICS REPORT ---")
print("Input tokens per day:", input_tokens)
print("Output tokens per day:", output_tokens)
print("Total tokens per day:", total_tokens)
print("Daily cost: $", round(daily_cost, 2))
print("Monthly cost: $", round(monthly_cost, 2))
print("Peak RPM with margin:", round(safe_rpm))
print("Peak TPM with margin:", round(safe_tpm))

# Check limits and budgets
print("\n--- BUDGET AND LIMIT CHECK ---")

if safe_rpm <= rpm_limit:
    print("RPM limit: PASS")
else:
    print("RPM limit: EXCEEDED")

if safe_tpm <= tpm_limit:
    print("TPM limit: PASS")
else:
    print("TPM limit: EXCEEDED")

if daily_cost <= daily_budget:
    print("Daily budget: PASS")
else:
    print("Daily budget: EXCEEDED")

if monthly_cost <= monthly_budget:
    print("Monthly budget: PASS")
else:
    print("Monthly budget: EXCEEDED")

print("\nRecommendation:")
if (safe_rpm <= rpm_limit and safe_tpm <= tpm_limit
        and daily_cost <= daily_budget
        and monthly_cost <= monthly_budget):
    print("The planned LLM usage is within the configured limits.")
else:
    print("Review the usage, limits, or budget before building the feature.")

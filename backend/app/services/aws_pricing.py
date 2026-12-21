import boto3
import json

# Create AWS Pricing API client
pricing = boto3.client(
    "pricing",
    region_name="ap-south-1"
)

# Define filters for AWS t3.large
filters = [
    {
        "Type": "TERM_MATCH",
        "Field": "instanceType",
        "Value": "t3.large"
    },
    {
        "Type": "TERM_MATCH",
        "Field": "location",
        "Value": "Asia Pacific (Mumbai)"
    },
    {
        "Type": "TERM_MATCH",
        "Field": "operatingSystem",
        "Value": "Linux"
    },
    {
        "Type": "TERM_MATCH",
        "Field": "tenancy",
        "Value": "Shared"
    },
    {
        "Type": "TERM_MATCH",
        "Field": "preInstalledSw",
        "Value": "NA"
    },
    {
        "Type": "TERM_MATCH",
        "Field": "capacitystatus",
        "Value": "Used"
    }
]

# Retrieve matching products
response = pricing.get_products(
    ServiceCode="AmazonEC2",
    Filters=filters,
    MaxResults=10
)

# Display results
for item in response["PriceList"]:
    product = json.loads(item)

    print(json.dumps(product, indent=4))
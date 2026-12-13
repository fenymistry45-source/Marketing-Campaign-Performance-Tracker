
print("=" * 50)
print("MARKETING CAMPAIGN PERFORMANCE TRACKER")
print("=" * 50)

print("Welcome to Marketing Campaign Tracker!")
print("Project Started Successfully.")


# Campaign Dataset

campaigns = [

    {
        "campaign_id": 1,
        "campaign_name": "Summer Sale",
        "channel": "Instagram",
        "start_date": "2026-01-05",
        "impressions": 10000,
        "clicks": 500,
        "conversions": 50,
        "spend": 2000
    },

    {
        "campaign_id": 2,
        "campaign_name": "Winter Offer",
        "channel": "Google",
        "start_date": "2026-01-10",
        "impressions": 15000,
        "clicks": 750,
        "conversions": 100,
        "spend": 3000
    },

    {
        "campaign_id": 3,
        "campaign_name": "New Year Sale",
        "channel": "Facebook",
        "start_date": "2026-01-15",
        "impressions": 8000,
        "clicks": 200,
        "conversions": 20,
        "spend": 1000
    },

    {
        "campaign_id": 4,
        "campaign_name": "Brand Awareness",
        "channel": "YouTube",
        "start_date": "2026-01-20",
        "impressions": 20000,
        "clicks": 1000,
        "conversions": 80,
        "spend": 4000
    },

    {
        "campaign_id": 5,
        "campaign_name": "Fashion Deals",
        "channel": "Instagram",
        "start_date": "2026-02-01",
        "impressions": 12000,
        "clicks": 600,
        "conversions": 90,
        "spend": 1800
    },

    {
        "campaign_id": 6,
        "campaign_name": "Mobile Ads",
        "channel": "Google",
        "start_date": "2026-02-05",
        "impressions": 18000,
        "clicks": 900,
        "conversions": 120,
        "spend": 2700
    },

    {
        "campaign_id": 7,
        "campaign_name": "Festival Offer",
        "channel": "Facebook",
        "start_date": "2026-02-10",
        "impressions": 9000,
        "clicks": 450,
        "conversions": 45,
        "spend": 1500
    },

    {
        "campaign_id": 8,
        "campaign_name": "Product Review",
        "channel": "YouTube",
        "start_date": "2026-02-15",
        "impressions": 25000,
        "clicks": 1250,
        "conversions": 100,
        "spend": 5000
    },

    {
        "campaign_id": 9,
        "campaign_name": "Beauty Products",
        "channel": "Instagram",
        "start_date": "2026-03-01",
        "impressions": 14000,
        "clicks": 700,
        "conversions": 140,
        "spend": 2100
    },

    {
        "campaign_id": 10,
        "campaign_name": "Online Shopping",
        "channel": "Google",
        "start_date": "2026-03-05",
        "impressions": 16000,
        "clicks": 800,
        "conversions": 80,
        "spend": 3200
    },

    {
        "campaign_id": 11,
        "campaign_name": "Food Promotion",
        "channel": "Facebook",
        "start_date": "2026-03-10",
        "impressions": 11000,
        "clicks": 550,
        "conversions": 55,
        "spend": 2200
    },

    {
        "campaign_id": 12,
        "campaign_name": "Travel Ads",
        "channel": "YouTube",
        "start_date": "2026-03-15",
        "impressions": 30000,
        "clicks": 1500,
        "conversions": 150,
        "spend": 4500
    },

    {
        "campaign_id": 13,
        "campaign_name": "Electronics Sale",
        "channel": "Instagram",
        "start_date": "2026-04-01",
        "impressions": 13000,
        "clicks": 650,
        "conversions": 65,
        "spend": 2600
    },

    {
        "campaign_id": 14,
        "campaign_name": "Education Ads",
        "channel": "Google",
        "start_date": "2026-04-05",
        "impressions": 22000,
        "clicks": 1100,
        "conversions": 110,
        "spend": 3300
    },

    {
        "campaign_id": 15,
        "campaign_name": "Zero Click Test",
        "channel": "Facebook",
        "start_date": "2026-04-10",
        "impressions": 5000,
        "clicks": 0,
        "conversions": 0,
        "spend": 500
    },

    {
        "campaign_id": 16,
        "campaign_name": "Zero Impression Test",
        "channel": "YouTube",
        "start_date": "2026-04-15",
        "impressions": 0,
        "clicks": 0,
        "conversions": 0,
        "spend": 300
    },

    {
        "campaign_id": 17,
        "campaign_name": "Zero Conversion Test",
        "channel": "Instagram",
        "start_date": "2026-05-01",
        "impressions": 10000,
        "clicks": 500,
        "conversions": 0,
        "spend": 1500
    },

    {
        "campaign_id": 18,
        "campaign_name": "Summer Collection",
        "channel": "Google",
        "start_date": "2026-05-05",
        "impressions": 19000,
        "clicks": 950,
        "conversions": 190,
        "spend": 2850
    },

    {
        "campaign_id": 19,
        "campaign_name": "Mega Discount",
        "channel": "Facebook",
        "start_date": "2026-05-10",
        "impressions": 17000,
        "clicks": 850,
        "conversions": 85,
        "spend": 3400
    },

    {
        "campaign_id": 20,
        "campaign_name": "New Product Launch",
        "channel": "YouTube",
        "start_date": "2026-05-15",
        "impressions": 28000,
        "clicks": 1400,
        "conversions": 210,
        "spend": 4200
    }

]

# Display Total Campaigns

print("\nTotal Campaigns:", len(campaigns))
print("\nCampaign Dataset Created Successfully!")


# Step 3: Calculate Campaign KPIs

def calculate_kpis(campaign):

    # Calculate CTR
    if campaign["impressions"] != 0:
        ctr = (campaign["clicks"] / campaign["impressions"]) * 100
        ctr = round(ctr, 2)
    else:
        ctr = "N/A"

    # Calculate Conversion Rate
    if campaign["clicks"] != 0:
        conversion_rate = (campaign["conversions"] / campaign["clicks"]) * 100
        conversion_rate = round(conversion_rate, 2)
    else:
        conversion_rate = "N/A"

    # Calculate CPC
    if campaign["clicks"] != 0:
        cpc = campaign["spend"] / campaign["clicks"]
        cpc = round(cpc, 2)
    else:
        cpc = "N/A"

    # Calculate CPA
    if campaign["conversions"] != 0:
        cpa = campaign["spend"] / campaign["conversions"]
        cpa = round(cpa, 2)
    else:
        cpa = "N/A"

    return {
        "CTR": ctr,
        "Conversion Rate": conversion_rate,
        "CPC": cpc,
        "CPA": cpa
    }

# Calculate KPIs for all campaigns

print("\n========== CAMPAIGN KPI REPORT ==========")

for campaign in campaigns:

    kpi = calculate_kpis(campaign)

    print("\nCampaign:", campaign["campaign_name"])
    print("Channel:", campaign["channel"])
    print("CTR:", kpi["CTR"], "%")
    print("Conversion Rate:", kpi["Conversion Rate"], "%")
    print("CPC: ₹", kpi["CPC"])
    print("CPA: ₹", kpi["CPA"])

    print("-----------------------------------------")


# Step 4: Data Validation

def validate_campaign(campaign):

    flags = []

    # Check negative values
    if campaign["impressions"] < 0:
        flags.append("Negative Impressions")

    if campaign["clicks"] < 0:
        flags.append("Negative Clicks")

    if campaign["conversions"] < 0:
        flags.append("Negative Conversions")

    if campaign["spend"] < 0:
        flags.append("Negative Spend")

    # Check incorrect campaign data
    if campaign["clicks"] > campaign["impressions"]:
        flags.append("Clicks Greater Than Impressions")

    if campaign["conversions"] > campaign["clicks"]:
        flags.append("Conversions Greater Than Clicks")

    # Check zero denominators
    if campaign["impressions"] == 0:
        flags.append("Zero Impressions - CTR N/A")

    if campaign["clicks"] == 0:
        flags.append("Zero Clicks - Conversion Rate and CPC N/A")

    if campaign["conversions"] == 0:
        flags.append("Zero Conversions - CPA N/A")

    return flags

# Display Data Quality Report

print("\n========== DATA QUALITY REPORT ==========")

for campaign in campaigns:

    flags = validate_campaign(campaign)

    if flags:
        print("\nCampaign:", campaign["campaign_name"])

        for flag in flags:
            print("Warning:", flag)

print("\nData Validation Completed!")


# Step 5: Campaign Comparison and Ranking

def compare_campaigns(campaigns, kpi_name):

    valid_campaigns = []

    for campaign in campaigns:

        kpi = calculate_kpis(campaign)

        value = kpi[kpi_name]

        if value != "N/A":
            valid_campaigns.append(
                (campaign["campaign_name"], value)
            )

    if not valid_campaigns:
        print("No valid campaign data available.")
        return

    # Find Highest and Lowest Campaign

    highest = max(valid_campaigns, key=lambda x: x[1])

    lowest = min(valid_campaigns, key=lambda x: x[1])

    print("\n========== CAMPAIGN RANKING ==========")

    print("Selected KPI:", kpi_name)

    print("Highest Campaign:", highest[0])
    print("Highest Value:", highest[1])

    print("Lowest Campaign:", lowest[0])
    print("Lowest Value:", lowest[1])


# Step 5: User Selected KPI Comparison

print("\n========== SELECT KPI FOR COMPARISON ==========")

print("1. CTR")
print("2. Conversion Rate")
print("3. CPC")
print("4. CPA")

choice = input("\nEnter your choice (1-4): ")

kpi_options = {
    "1": "CTR",
    "2": "Conversion Rate",
    "3": "CPC",
    "4": "CPA"
}

if choice in kpi_options:

    selected_kpi = kpi_options[choice]

    print("\nYou Selected:", selected_kpi)

    compare_campaigns(campaigns, selected_kpi)

else:
    print("\nInvalid Choice! Please select between 1 and 4.")



# Step 6: Channel-wise Performance Comparison

def compare_channels(campaigns):

    channel_data = {}

    # Group campaigns by channel
    for campaign in campaigns:

        channel = campaign["channel"]

        if channel not in channel_data:
            channel_data[channel] = {
                "impressions": 0,
                "clicks": 0,
                "conversions": 0,
                "spend": 0
            }

        channel_data[channel]["impressions"] += campaign["impressions"]
        channel_data[channel]["clicks"] += campaign["clicks"]
        channel_data[channel]["conversions"] += campaign["conversions"]
        channel_data[channel]["spend"] += campaign["spend"]

    # Display channel report
    print("\n========== CHANNEL PERFORMANCE REPORT ==========")

    for channel, data in channel_data.items():

        impressions = data["impressions"]
        clicks = data["clicks"]
        conversions = data["conversions"]
        spend = data["spend"]

        ctr = round((clicks / impressions) * 100, 2) if impressions != 0 else "N/A"

        conversion_rate = round((conversions / clicks) * 100, 2) if clicks != 0 else "N/A"

        cpc = round(spend / clicks, 2) if clicks != 0 else "N/A"

        cpa = round(spend / conversions, 2) if conversions != 0 else "N/A"

        print("\nChannel:", channel)
        print("Total Impressions:", impressions)
        print("Total Clicks:", clicks)
        print("Total Conversions:", conversions)
        print("Total Spend: ₹", spend)
        print("CTR:", ctr)
        print("Conversion Rate:", conversion_rate)
        print("CPC: ₹", cpc)
        print("CPA: ₹", cpa)

        print("----------------------------------------")

# Run Channel Comparison

compare_channels(campaigns)


# Step 7: Final Campaign Summary Report

def generate_summary(campaigns):

    total_impressions = 0
    total_clicks = 0
    total_conversions = 0
    total_spend = 0
    total_quality_issues = 0

    valid_campaigns = []

    # Calculate Total Values
    for campaign in campaigns:

        total_impressions += campaign["impressions"]
        total_clicks += campaign["clicks"]
        total_conversions += campaign["conversions"]
        total_spend += campaign["spend"]

        # Check Data Quality
        flags = validate_campaign(campaign)
        total_quality_issues += len(flags)

        # Calculate Campaign KPI
        kpi = calculate_kpis(campaign)

        if kpi["CTR"] != "N/A":
            valid_campaigns.append(
                (campaign["campaign_name"], kpi["CTR"])
            )

    # Find Best and Worst Campaign by CTR
    if valid_campaigns:

        best_campaign = max(valid_campaigns, key=lambda x: x[1])
        worst_campaign = min(valid_campaigns, key=lambda x: x[1])

    else:
        best_campaign = ("N/A", "N/A")
        worst_campaign = ("N/A", "N/A")

    # Create Summary Report
    report = f"""
========================================
       FINAL CAMPAIGN SUMMARY REPORT
========================================

Total Campaigns: {len(campaigns)}

Total Impressions: {total_impressions}

Total Clicks: {total_clicks}

Total Conversions: {total_conversions}

Total Advertising Spend: Rs. {total_spend}

Best Performing Campaign (By CTR):
{best_campaign[0]} - {best_campaign[1]}%

Worst Performing Campaign (By CTR):
{worst_campaign[0]} - {worst_campaign[1]}%

Total Data Quality Flags: {total_quality_issues}

========================================
          REPORT COMPLETED
========================================
"""

    print(report)

    # Save Report to File
    with open("report.txt", "w") as file:
        file.write(report)

    print("Report saved successfully in report.txt")

# Generate Final Report

generate_summary(campaigns)
import pandas as pd
import os

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Sample phishing and legitimate emails
emails = [
    # Phishing emails (label = 1)
    {
        'from': 'security@paypa1-verify.com',
        'subject': 'URGENT: Verify Your Account NOW!!!',
        'body': 'Your account will be suspended! Click here: http://paypa1.com/verify You won $5000!',
        'reply_to': 'hacker@evil.com',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'admin@bank-secure.tk',
        'subject': 'Action Required: Confirm Your Identity',
        'body': 'Dear customer, we detected suspicious activity. Verify now: http://192.168.1.1/login',
        'reply_to': 'admin@bank-secure.tk',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'prize@lottery-winner.xyz',
        'subject': 'Congratulations! You Won!!!',
        'body': 'YOU ARE A WINNER! Claim your $10,000 prize immediately! Click: http://bit.ly/claim',
        'reply_to': 'prize@lottery-winner.xyz',
        'has_attachments': 1,
        'label': 1
    },
    {
        'from': 'support@amaz0n-security.com',
        'subject': 'Your order has been suspended',
        'body': 'Payment failed! Update your credit card: http://amazon-update.ml/billing URGENT!',
        'reply_to': 'noreply@suspicious.com',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'admin@g00gle-verify.com',
        'subject': 'Verify your Google account',
        'body': 'Unusual activity detected! Verify immediately or lose access: http://google-verify.tk/login',
        'reply_to': 'admin@g00gle-verify.com',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'winner@freemoney.ga',
        'subject': 'You have WON $1,000,000!!!',
        'body': 'CONGRATULATIONS!!! Click to claim your prize NOW: http://claim-prize.ml/winner',
        'reply_to': 'scam@freemoney.ga',
        'has_attachments': 1,
        'label': 1
    },
    {
        'from': 'security@micr0soft-alert.com',
        'subject': 'ALERT: Your computer is infected!',
        'body': 'VIRUS DETECTED! Call support immediately: http://fix-pc.tk/support or lose all data!!!',
        'reply_to': 'help@virus-scam.com',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'billing@netf1ix-payment.com',
        'subject': 'Your Netflix payment failed',
        'body': 'Update payment info now or account suspended: http://netflix-billing.xyz/update',
        'reply_to': 'billing@netf1ix-payment.com',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'tax@irs-refund.ga',
        'subject': 'IRS Tax Refund - Claim Now!',
        'body': 'You are eligible for $3,500 refund! Claim here: http://irs-claim.tk/refund Social Security needed!',
        'reply_to': 'tax@irs-refund.ga',
        'has_attachments': 0,
        'label': 1
    },
    {
        'from': 'support@app1e-security.com',
        'subject': 'Your iCloud storage is full',
        'body': 'Account will be deleted! Upgrade now: http://icloud-upgrade.ml/buy URGENT!!!',
        'reply_to': 'support@app1e-security.com',
        'has_attachments': 0,
        'label': 1
    },
    
    # Legitimate emails (label = 0)
    {
        'from': 'colleague@company.com',
        'subject': 'Meeting tomorrow at 2pm',
        'body': 'Hi, just confirming our meeting tomorrow at 2pm in conference room B. Thanks, John',
        'reply_to': 'colleague@company.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'noreply@github.com',
        'subject': 'Your pull request was merged',
        'body': 'Pull request #123 was merged into main branch. View details: https://github.com/user/repo',
        'reply_to': 'noreply@github.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'notifications@linkedin.com',
        'subject': 'You have 3 new connection requests',
        'body': 'People want to connect with you on LinkedIn. View your invitations at https://linkedin.com',
        'reply_to': 'notifications@linkedin.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'billing@aws.amazon.com',
        'subject': 'Your AWS bill for December',
        'body': 'Your AWS usage for December is $45.67. View invoice at https://aws.amazon.com/billing',
        'reply_to': 'billing@aws.amazon.com',
        'has_attachments': 1,
        'label': 0
    },
    {
        'from': 'team@slack.com',
        'subject': 'Weekly digest',
        'body': 'Here is your weekly activity summary for your workspace. 25 messages this week.',
        'reply_to': 'team@slack.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'updates@twitter.com',
        'subject': 'Your tweet got 50 likes',
        'body': 'Your recent tweet is getting attention. See who liked it: https://twitter.com/notifications',
        'reply_to': 'updates@twitter.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'receipts@uber.com',
        'subject': 'Your ride receipt',
        'body': 'Thank you for riding with Uber. Your fare was $15.50. View receipt: https://uber.com/receipts',
        'reply_to': 'receipts@uber.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'hr@mycompany.com',
        'subject': 'Holiday schedule reminder',
        'body': 'Reminder: Office will be closed Dec 24-26 for holidays. Happy holidays from the HR team!',
        'reply_to': 'hr@mycompany.com',
        'has_attachments': 1,
        'label': 0
    },
    {
        'from': 'newsletter@medium.com',
        'subject': 'Top stories this week',
        'body': 'Here are the most popular articles from writers you follow this week.',
        'reply_to': 'newsletter@medium.com',
        'has_attachments': 0,
        'label': 0
    },
    {
        'from': 'support@zoom.us',
        'subject': 'Recording available',
        'body': 'Your meeting recording is ready. Access it here: https://zoom.us/recordings',
        'reply_to': 'support@zoom.us',
        'has_attachments': 0,
        'label': 0
    }
]

# Create DataFrame
df = pd.DataFrame(emails)

# Save to CSV
df.to_csv('data/sample_emails.csv', index=False)

print("="*60)
print("✅ Dataset created successfully!")
print("="*60)
print(f"Total emails: {len(df)}")
print(f"Phishing emails: {df[df['label']==1].shape[0]}")
print(f"Legitimate emails: {df[df['label']==0].shape[0]}")
print(f"\nSaved to: data/sample_emails.csv")
print("="*60)
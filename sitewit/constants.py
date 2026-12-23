class CampaignServiceTypes:
    QUICKSTART = 'quickstart'


class BillingTypes:
    AUTOMATIC = 'Automatic'
    TRIGGERED = 'Triggered'


class CampaignTypes:
    DISPLAY = 'display'
    SEARCH = 'search'


CAMPAIGN_SERVICES = {
    CampaignServiceTypes.QUICKSTART: 'QuickStart Campaign'
}
SPEND_CHARGE_ITEM_TYPES = ('DisplayCampaignSpend', 'SearchCampaignSpend')

from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    protocol = 'https'
    domain = 'www.isonacademy.com' 

    def items(self):
        return [
            'home','about','gallery','contact','courses',
            'autocad','revit','arcdes','diparc','buss',
            'aiml','bim','analy','datasci','digi_market',
            'fullstack','hr','office','product_des',
            'primavera','struct'
        ]

    def location(self, item):
        return reverse(item)
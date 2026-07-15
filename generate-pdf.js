const { chromium } = require('playwright');

(async () => {
    const browser = await chromium.launch();
    const page = await browser.newPage();
    
    await page.goto('file:///C:/Users/rprad/Documents/project/bills/output/Kathy_Wilson_Georgia_Power_Utility_Bill.html', {
        waitUntil: 'networkidle'
    });
    
    await page.pdf({
        path: 'C:/Users/rprad/Documents/project/bills/output/Kathy_Wilson_Georgia_Power_Utility_Bill.pdf',
        format: 'Letter',
        printBackground: true,
        margin: { top: '0', right: '0', bottom: '0', left: '0' }
    });
    
    await browser.close();
    console.log('PDF generated successfully');
})();

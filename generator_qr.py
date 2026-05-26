import qrcode
linkedin_link = "https://www.linkedin.com/in/darshankumar-koguru-47a477309/"
portfolio_link="https://portfolio-spark-32.lovable.app"
# LinkedIn qrcode
linkedin_qr = qrcode.make(linkedin_link)
linkedin_qr.save("linkedin_qr.png")
#instagram qrcode
portfolio_qr=qrcode.make(portfolio_link)
portfolio_qr.save("portfolio_qr.png")

print(" QR Codes generated successfully!")
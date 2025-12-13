from fpdf import FPDF # type: ignore
from fpdf.enums import XPos, YPos # type: ignore
from PIL import Image # type: ignore
import os

def main():
    name = input("Name: ").strip()
    
    # create a pdf object with portrait orientation and A4 format and unit measurements in mm
    pdf = FPDF(orientation='P', unit= 'mm', format='A4')

    # disable the automatic page breaks preventing the PDF to overflow from one page into another
    pdf.set_auto_page_break(False)

    # add a single page to the pdf so that we can proceed with putting image and writing text
    pdf.add_page()

    # page dimensions for centering later: A4(210 mm, 297 mm)
    width = pdf.w
    height = pdf.h
    # print(f"Width: {width}")
    # print(f"Height: {height}")

    # set the font otherwise throws FPDFException error
    # add a centered title at the top, the width 0 extends to the right margin
    pdf.add_font("NotoSans", "", "NotoSans-Regular.ttf")
    pdf.add_font("NotoSans", "B", "NotoSans-Bold.ttf")
    pdf.set_font("NotoSans", size=20)
    

    # pdf.cell(0, 15, "CS50 Shirtificate", ln=1, align="C")
    pdf.cell(
    0,
    15,
    "CS50 Shirtificate",
    align="C",
    new_x=XPos.LMARGIN,
    new_y=YPos.NEXT
)
    

    # We want the shirt centered and at a chosen width (mm).
    # Use Pillow to read the image’s pixel dimensions so we keep aspect ratio.
    img_path = "shirtificate.png"
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"{img_path} not found in current folder")
    
    # choose target image width in mm
    img_target_w = 120.0  # tweak if you want it larger/smaller

    with Image.open(img_path) as im:
        orign_w_px, orign_h_px = im.size
    
    # compute target height (preserve aspect ratio)
    img_target_h = img_target_w * (orign_h_px / orign_w_px)

    # center horizontally
    page_w = pdf.w
    img_x = (page_w - img_target_w) / 2

    # choose vertical position (mm from top). Adjust until it looks good.
    img_y = 40.0

    # place image
    pdf.image(img_path, x=img_x, y=img_y, w=img_target_w)


    # set name style
    pdf.add_font("NotoSans", "B", "NotoSans-Bold.ttf")        # choose size; tweak for long names
    pdf.set_text_color(255, 255, 255)    # white color


    # width of name in mm
    name_w = pdf.get_string_width(name)

    # horizontal center
    name_x = (page_w - name_w) / 2


    # vertical: position over the shirt chest; adjust the multiplier until it looks right
    name_y = img_y + (0.40 * img_target_h)


    # write name
    pdf.set_xy(name_x, name_y)
    pdf.cell(name_w, 10, name, border=0, ln=1, align="C")

    # outputs the pdf- shows the centered title near the top
    pdf.output("shirtificate.pdf")
    print("Created shirtificate.pdf")


if __name__ == "__main__":
    main()
from pdf2image import convert_from_path


def pdf_to_images(pdf_path, max_pages=5):

    # Limit to max_pages to avoid hanging on very long documents
    images = convert_from_path(pdf_path, last_page=max_pages)

    image_paths = []

    for i, image in enumerate(images):

        path = f"temp/page_{i}.png"

        image.save(path, "PNG")

        image_paths.append(path)

    return image_paths
import json
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML


def flatten_json(y, parent_key='', sep='.'):
    items = {}
    if isinstance(y, dict):
        for k, v in y.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            items.update(flatten_json(v, new_key, sep=sep))
    elif isinstance(y, list):
        for i, v in enumerate(y):
            new_key = f"{parent_key}[{i}]"
            if v is not None:
                items.update(flatten_json(v, new_key, sep=sep))
    else:
        if y is not None and str(y).strip() != "":
            items[parent_key] = y
    return items


def render_html(definition_path, data_path, output_html_path, output_pdf_path):
    with open(definition_path, 'r', encoding='utf-8') as def_file:
        definition = json.load(def_file)

    with open(data_path, 'r', encoding='utf-8') as data_file:
        data = json.load(data_file)

    flat_data = flatten_json(data)

    main_title = definition[0].get("title", "Form Summary")

    sections = []
    for form in definition:
        for component in form.get("components", []):
            if component.get("type") == "panel":
                section_title = component.get("title", "Section")
                section_data = []

                for sub_component in component.get("components", []):
                    key = sub_component.get("key")
                    label = sub_component.get("label", key)
                    if key and key in flat_data:
                        value = flat_data[key]
                        section_data.append((label, value))

                if section_data:
                    sections.append({"title": section_title, "fields": section_data})

    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template("template.html")
    html_out = template.render(main_title=main_title, sections=sections)

    with open(output_html_path, "w", encoding="utf-8") as f:
        f.write(html_out)

    HTML(output_html_path).write_pdf(output_pdf_path)


if __name__ == "__main__":
    render_html(
        "definition.json",
        "data.json",
        "output.html",
        "output.pdf"
    )

from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict
import json
import re


@dataclass
class DocumentParagraph:
    doc_id: str
    file_name: str
    file_path: str
    file_type: str
    paragraph_id: int
    text: str


class DocumentLoader:
    def __init__(self, supported_exts=None):
        if supported_exts is None:
            supported_exts = [".txt", ".md"]

        self.supported_exts = supported_exts

    def load_documents(self, input_dir: str) -> List[DocumentParagraph]:
        input_path = Path(input_dir)

        if not input_path.exists():
            raise FileNotFoundError(f"目录不存在: {input_dir}")

        all_paragraphs: List[DocumentParagraph] = []

        for file_path in input_path.rglob("*"):
            if not file_path.is_file():
                continue

            if file_path.suffix.lower() not in self.supported_exts:
                continue

            text = self._read_file(file_path)
            paragraphs = self._split_paragraphs(text)

            doc_id = file_path.stem
            file_name = file_path.name
            file_type = file_path.suffix.lower()

            for idx, paragraph_text in enumerate(paragraphs, start=1):
                paragraph = DocumentParagraph(
                    doc_id=doc_id,
                    file_name=file_name,
                    file_path=str(file_path),
                    file_type=file_type,
                    paragraph_id=idx,
                    text=paragraph_text,
                )
                all_paragraphs.append(paragraph)

        return all_paragraphs

    def _read_file(self, file_path: Path) -> str:
        encodings = ["utf-8", "utf-8-sig", "gb18030", "gbk"]

        for encoding in encodings:
            try:
                with open(file_path, "r", encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue

        raise ValueError(f"无法解码文件: {file_path}")

    def _split_paragraphs(self, text: str) -> List[str]:
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        raw_paragraphs = re.split(r"\n\s*\n+", text)

        paragraphs = []
        for p in raw_paragraphs:
            p = p.strip()
            if not p:
                continue

            p = re.sub(r"[ \t]+", " ", p)
            paragraphs.append(p)

        return paragraphs

    def save_to_json(self, paragraphs: List[DocumentParagraph], output_path: str):
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        data: List[Dict] = [asdict(p) for p in paragraphs]

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


# if __name__ == "__main__":
#     loader = DocumentLoader()

#     input_dir = "data/raw_docs"
#     output_path = "data/processed/paragraphs.json"

#     paragraphs = loader.load_documents(input_dir)
#     loader.save_to_json(paragraphs, output_path)

#     print(f"读取完成，共得到 {len(paragraphs)} 个段落")
#     print(f"结果已保存到: {output_path}")

#     for p in paragraphs[:5]:
#         print("-" * 50)
#         print(f"文档: {p.file_name}")
#         print(f"段落编号: {p.paragraph_id}")
#         print(f"内容预览: {p.text[:100]}")
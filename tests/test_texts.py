import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class MenuTextLocalization(unittest.TestCase):
    def test_simplified_chinese_language_is_generated(self):
        namespace = {'__name__': 'texts_test'}
        source = (ROOT / 'src' / 'texts.py').read_text(encoding='utf-8')
        exec(compile(source, str(ROOT / 'src' / 'texts.py'), 'exec'), namespace)

        self.assertIn('zh-CN', namespace['LANGS'])
        zh_texts = namespace['ZH_TEXTS']
        self.assertEqual(zh_texts[1], 'CarPlay 高级设置')
        self.assertEqual(zh_texts[36], '设置')

        with tempfile.NamedTemporaryFile(suffix='.zip') as archive:
            namespace['main'](archive.name)
            with zipfile.ZipFile(archive.name) as z:
                self.assertIn('zh-CN.txt', z.namelist())
                body = z.read('zh-CN.txt').decode('utf-8')
                self.assertTrue(body.startswith('100000=简体中文\n'))
                self.assertIn('1=CarPlay 高级设置\n', body)
                self.assertIn('62=歌曲切换时显示标题\n', body)

    def test_hardcoded_runtime_labels_include_simplified_chinese(self):
        hud = (ROOT / 'src' / 'hud.h').read_text(encoding='utf-8')
        hook = (ROOT / 'src' / 'rghook.c').read_text(encoding='utf-8')
        self.assertIn('kRoundZh', hud)
        self.assertIn('kLeftZh', hud)
        self.assertIn('kRightZh', hud)
        self.assertIn('kUturnZh', hud)
        self.assertIn('kHourZh', hud)
        self.assertIn('kDirZh', hud)
        self.assertIn('kExitZh', hud)
        self.assertIn('\\xe5\\x89\\xa9\\xe4\\xbd\\x99', hud)
        self.assertIn('\\xe5\\xb7\\xb2\\xe5\\x88\\xb0\\xe8\\xbe\\xbe\\xe7\\x9b\\xae\\xe7\\x9a\\x84\\xe5\\x9c\\xb0', hud)
        self.assertIn('0xE7, 0x82, 0xB9', hook)
        self.assertIn('0xE5, 0x87, 0xBA', hook)


if __name__ == '__main__':
    unittest.main()

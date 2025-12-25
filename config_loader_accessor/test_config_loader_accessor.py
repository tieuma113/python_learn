import json
import tempfile
import unittest

from config_loader_accessor.config_loader_accessor import load_config, make_config_accessor


class TestConfigLoaderAccessor(unittest.TestCase):
    def test_make_config_accessor_success(self) -> None:
        cfg = {"db": {"host": "localhost", "port": 5432}}
        get = make_config_accessor(cfg)

        self.assertEqual(get("db.host"), "localhost")
        self.assertEqual(get("db.port"), 5432)

    def test_missing_key_returns_default(self) -> None:
        cfg = {"db": {"host": "localhost"}}
        get = make_config_accessor(cfg)

        self.assertIsNone(get("db.user"))
        self.assertEqual(get("db.user", "x"), "x")

    def test_non_dict_mid_path_returns_default(self) -> None:
        cfg = {"db": {"host": "localhost"}}
        get = make_config_accessor(cfg)

        self.assertIsNone(get("db.host.ip"))
        self.assertEqual(get("db.host.ip", 10), 10)

    def test_empty_key_returns_default(self) -> None:
        get = make_config_accessor({"db": {"host": "localhost"}})

        self.assertIsNone(get(""))
        self.assertIsNone(get("   "))
        self.assertEqual(get("", 123), 123)

    def test_empty_segment_returns_default(self) -> None:
        get = make_config_accessor({"db": {"host": "localhost"}})

        self.assertIsNone(get("db..host"))
        self.assertIsNone(get(".db"))
        self.assertIsNone(get("db."))

    def test_empty_config_always_default(self) -> None:
        get = make_config_accessor({})

        self.assertIsNone(get("a.b.c"))
        self.assertEqual(get("a.b.c", 1), 1)

    def test_load_config_file_not_found(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_config("definitely-not-exist.json")

    def test_load_config_invalid_json_raises_value_error(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=True) as file:
            file.write("{not-json")
            file.flush()

            with self.assertRaises(ValueError):
                load_config(file.name)

    def test_load_config_valid_json(self) -> None:
        payload = {"a": {"b": 1}}
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=True) as file:
            json.dump(payload, file)
            file.flush()

            self.assertEqual(load_config(file.name), payload)


if __name__ == "__main__":
    unittest.main()


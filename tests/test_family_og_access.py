"""Contract guard for FAMILY OG's client-only license and simplified menu."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FamilyOGAccessContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / 'main.m').read_text()
        cls.feature = cls.source.split('// FAMILY OG: license-only connection.')[1].split('static UIViewController *wq_make_root_view_controller(void)')[0]

    def test_only_existing_license_endpoints(self):
        self.assertIn('/v1/activate', self.feature)
        self.assertIn('/v1/license/status', self.feature)
        for forbidden in ['/admin/', '/v1/patches', '/v1/reseller', 'PRUEBA-2026']:
            self.assertNotIn(forbidden, self.feature)

    def test_no_local_demo_key_anywhere(self):
        self.assertNotIn('PRUEBA-2026', self.source)

    def test_secure_token_storage_and_recheck(self):
        self.assertIn('SecItemCopyMatching', self.feature)
        self.assertIn('SecItemAdd', self.feature)
        self.assertIn('checkSavedToken', self.feature)
        self.assertIn('viewDidAppear:', self.feature)
        self.assertIn('if (approved) { [strongSelf openMenu]; return; }', self.feature)

    def test_only_apps_in_new_menu(self):
        menu = self.source.split('@implementation WQPrismTabController')[1].split('@end')[0]
        self.assertIn('WQAppsViewController *apps = [WQAppsViewController new]', menu)
        self.assertIn('self.viewControllers = @[appsNav];', menu)
        self.assertIn('UIViewController *menu = [WQPrismTabController new];', self.feature)
        self.assertNotIn('WQFamilyOGRouteViewController', self.source)
        self.assertNotIn('setTitle:@"IR A RUTA"', self.feature)

    def test_original_background_kept(self):
        self.assertTrue((ROOT / 'FamilyOGBackground.jpg').is_file())
        self.assertIn('FamilyOGBackground', self.feature)
        self.assertIn('FamilyOGBackground', (ROOT / 'WQApps.m').read_text())


if __name__ == '__main__':
    unittest.main()

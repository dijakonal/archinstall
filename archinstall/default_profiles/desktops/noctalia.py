from typing import override

from archinstall.default_profiles.profile import DisplayServerType, GreeterType, Profile, ProfileType
from archinstall.default_profiles.xorg import XorgProfile

class NoctaliaProfile(Profile):
    def __init__(self) -> None:
        super().__init__(
            'Noctalia',
            ProfileType.DesktopEnv,
			support_gfx_driver=True,
			display_server=DisplayServerType.Wayland,
        )

    @property
    @override
    def packages(self) -> list[str]:
        return [
            'noctalia',
            'niri',
            'noctalia-greeter',
            'alacritty',
            'xdg-desktop-portal-gnome',
            'xdg-desktop-portal-gtk',
            'xwayland-satellite',
            'fuzzel',
        ]

    @property
    @override
    def default_greeter_type(self) -> GreeterType:
        return GreeterType.GreetdNoctalia

    @override
    def post_install(self, install_session: 'Installer') -> None:
        super().post_install(install_session)
        config_dir = install_session.target / 'etc/skel/.config/niri'
        config_dir.mkdir(parents=True, exist_ok=True)
        (config_dir / 'config.kdl').write_text('spawn-at-startup "noctalia"\n')
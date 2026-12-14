from typing import TYPE_CHECKING, override

from archinstall.default_profiles.profile import DisplayServerType, GreeterType, Profile, ProfileType

if TYPE_CHECKING:
	from archinstall.lib.installer import Installer
	from archinstall.lib.models.users import User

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
    def provision(self, install_session: 'Installer', users: list['User']) -> None:
        for user in users:
            home = install_session.target / 'home' / user.username
            niri_dir = home / '.config/niri'
            niri_dir.mkdir(parents=True, exist_ok=True)
            config_file = niri_dir / 'config.kdl'
            if not config_file.exists():
                config_file.write_text('spawn-at-startup "noctalia"\n')
                install_session.arch_chroot(f'chown -R {user.username}:{user.username} /home/{user.username}/.config')

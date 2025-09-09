from __future__ import (absolute_import, division, print_function)

# You can import any python module as needed.
import os
import subprocess

# You always need to import ranger.api.commands here to get the Command class:
from ranger.api.commands import Command

class yank_clipboard(Command):
    """:yank_clipboard <filename>

    Good ol' yank command but with clipboard support, to facilitate copying and pasting files to different apps
    """

    def execute(self):
        if self.arg(1):
            target_file = self.rest(1)
        else:
            target_file = self.fm.thisfile.path
        
        if not os.path.exists(target_file):
            self.fm.notify("The given file does not exist!", bad=True)
            return

        mime_type = os.popen("file -b --mime-type " + target_file).read().replace("\n", " ")
        subprocess.call("magick " + target_file + " png:- | xclip -selection clipboard -t image/png -i", shell=True)

        

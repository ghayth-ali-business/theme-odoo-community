import { patch } from "@web/core/utils/patch";
import { Dialog } from "@web/core/dialog/dialog";
import { session } from "@web/session";

/**
 * A full screen button in the header of every large dialog, and a per-user choice
 * to open them full screen.
 *
 * Small confirmation dialogs keep their size: making "Are you sure?" fill the
 * screen helps nobody.
 */
patch(Dialog.prototype, {
    setup() {
        super.setup(...arguments);
        if (session.ghx_dialog_size === "full" && this.ghxCanResize) {
            this.dialogSize.set("fs");
        }
    },

    get ghxCanResize() {
        return this.design !== "minimal" && !this.isFullscreen;
    },

    get ghxIsMaximized() {
        return this.size === "fs";
    },

    ghxToggleSize() {
        if (this.ghxIsMaximized) {
            this.dialogSize.set(this.ghxSizeBefore);
        } else {
            this.ghxSizeBefore = this.dialogSize();
            this.dialogSize.set("fs");
        }
    },
});

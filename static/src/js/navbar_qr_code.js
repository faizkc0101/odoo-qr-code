/** @odoo-module **/
import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

class SystrayIcon extends Component {
    setup() {
         this.orm = useService("orm");
         this.state = useState({
            showBox: false,
            imageData: '',
            inputText: '',
        });
    }
    toggleBox() {
        this.state.showBox = !this.state.showBox;
    }
    onInputChange(ev) {
        this.state.inputText = ev.target.value;
    }
    onReset() {
        this.state.inputText = '';
        this.state.imageData = '';
    }
    async onGenerate() {
        const text = this.state.inputText
        if (text){
            const result = await this.orm.call("qr.code", "generator_qr_code", [0], { val: text });
            this.state.imageData = result
        }
    }
    async onDownload() {
        const text = this.state.inputText;
        if (text) {
            const action = await this.orm.call("qr.code", "download_image", [1], { val: text, text: text });
            if (action && action.url) {
                window.open(action.url);
            }
        }
    }

}
SystrayIcon.template = "systray_icon";

export const systrayItem = {
    Component: SystrayIcon,
};

registry.category("systray").add("SystrayIcon", systrayItem, { sequence: 1 });



/* Stable Bluetooth identity without per-board builds or bond resets. */
#include <errno.h>
#include <zephyr/drivers/hwinfo.h>
#include <zephyr/settings/settings.h>
#include <zephyr/sys/printk.h>
#include <zmk/ble.h>

static int set_device_name(void) {
    uint8_t id[8];
    ssize_t len = hwinfo_get_device_id(id, sizeof(id));
    if (len != sizeof(id)) {
        return len < 0 ? (int)len : -EIO;
    }

    /* Eight hex digits keep the complete name within BLE's 16-byte budget.
     * Zephyr's nRF driver returns the factory DEVICEID in big-endian order.
     */
    char name[17];
    snprintk(name, sizeof(name), "vibekbd %02X%02X%02X%02X",
             id[4], id[5], id[6], id[7]);
    return zmk_ble_set_device_name(name);
}

/* Run after Bluetooth/ZMK restore settings (priority 0), so a previously
 * persisted generic name cannot overwrite the board's hardware suffix.
 */
SETTINGS_STATIC_HANDLER_DEFINE_WITH_CPRIO(vibekbd_name, "vibekbd_name", NULL, NULL,
                                        set_device_name, NULL, 10);

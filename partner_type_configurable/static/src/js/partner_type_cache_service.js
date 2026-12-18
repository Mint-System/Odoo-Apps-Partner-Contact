import { rpcBus } from "@web/core/network/rpc";
import { UPDATE_METHODS } from "@web/core/orm_plugin";
import { registry } from "@web/core/registry";

/**
 * The partner type selection is delivered with the cached view descriptions
 * (get_views). Clear that cache whenever an address type is changed so that
 * new types show up without a browser reload.
 */
export const partnerTypeCacheService = {
    start() {
        rpcBus.addEventListener("RPC:RESPONSE", (ev) => {
            const { model, method } = ev.detail.data.params || {};
            if (
                model === "res.partner.type" &&
                UPDATE_METHODS.includes(method) &&
                !ev.detail.error
            ) {
                rpcBus.trigger("CLEAR-CACHES", "get_views");
            }
        });
    },
};

registry.category("services").add("partner_type_cache", partnerTypeCacheService);

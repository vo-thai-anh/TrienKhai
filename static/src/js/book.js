// Book Management JavaScript

openerp.nha_sach = function(instance) {
    var _t = instance.web._t,
        _lt = instance.web._lt;
    var QWeb = instance.web.qweb;

    instance.nha_sach = {};

    // Book Dashboard Widget
    instance.nha_sach.BookDashboard = instance.web.Widget.extend({
        template: 'BookDashboard',

        init: function(parent, options) {
            this._super(parent, options);
            this.stats = {};
        },

        start: function() {
            var self = this;
            this.load_stats().then(function() {
                self.render_stats();
            });
            return this._super();
        },

        load_stats: function() {
            var self = this;
            return new instance.web.Model('book.book').call('get_dashboard_stats').then(function(result) {
                self.stats = result;
            });
        },

        render_stats: function() {
            var self = this;
            _.each(this.stats, function(value, key) {
                self.$('.oe_book_' + key + ' .oe_book_value').text(value);
            });
        }
    });

    // Add to registry
    instance.web.client_actions.add('book.dashboard', 'instance.nha_sach.BookDashboard');
};
(function ($) {
    "use strict";

    var STATIC_URL = window.STATIC_URL || "/static/";

    /* Loader */
    $(window).on("load", function () {
        $(".bix-loader").fadeOut("slow");
    });

    /* Flash messages */
    setTimeout(function () {
        $("#site-messages").fadeOut("slow");
    }, 5000);

    /* Aos animation on scroll */
    AOS.init({
        once: true,
    });

    /* Header fixed */
    $(function () {
        var header = $(".bix-static");
        $(window).scroll(function () {
            var scroll = $(window).scrollTop();

            if (scroll >= 10) {
                header.removeClass('bix-static').addClass("bix-fixed");
            } else {
                header.removeClass("bix-fixed").addClass('bix-static');
            }
        });
    });

    /* Mobile menu slider */
    $('.navbar-toggler').on("click", function () {
        $('.bix-sidebar-overlay').fadeIn();
        $('.bix-mobile-menu').addClass("bix-menu-open");
    });

    $('.bix-sidebar-overlay, .bix-close').on("click", function () {
        $('.bix-sidebar-overlay').fadeOut();
        $('.bix-mobile-menu').removeClass("bix-menu-open");
    });

    function ResponsiveMobilemsMenu() {
        var $msNav = $(".bix-menu-content, .overlay-menu"),
            $msNavSubMenu = $msNav.find(".sub-menu");
        $msNavSubMenu.parent().prepend('<span class="menu-toggle"></span>');

        $msNav.on("click", "li a, .menu-toggle", function (e) {
            var $this = $(this);
            if ($this.attr("href") === "#" || $this.hasClass("menu-toggle")) {
                e.preventDefault();
                if ($this.siblings("ul:visible").length) {
                    $this.parent("li").removeClass("active");
                    $this.siblings("ul").slideUp();
                    $this.parent("li").find("li").removeClass("active");
                    $this.parent("li").find("ul:visible").slideUp();
                } else {
                    $this.parent("li").addClass("active");
                    $this.closest("li").siblings("li").removeClass("active").find("li").removeClass("active");
                    $this.closest("li").siblings("li").find("ul:visible").slideUp();
                    $this.siblings("ul").slideDown();
                }
            }
        });
    }

    ResponsiveMobilemsMenu();

    $('.mobile-menu li a').on("click", function () {
        $('.bix-sidebar-overlay').fadeOut();
        $('.bix-mobile-menu').removeClass("bix-menu-open");
    });

    /*-- On click menu scroll section to section -- */
    // Cache selectors
    var lastId,
        topMenu = $(".bix-menu"),
        topMenuHeight = topMenu.outerHeight() + 15,
        // All list items
        menuItems = topMenu.find("a"),
        // Anchors corresponding to menu items
        scrollItems = menuItems.map(function () {
            var item = $($(this).attr("href"));
            if (item.length) { return item; }
        });

    // Bind click handler to menu items
    menuItems.on("click", function (e) {
        var href = $(this).attr("href"),
            target = href === "#" ? null : $(href);
        if (target && !target.length) { return; }
        var offsetTop = target ? target.offset().top - topMenuHeight + 1 : 0;
        $('html, body').stop().animate({
            scrollTop: offsetTop
        }, 300);
        e.preventDefault();
    });

    // Bind to scroll
    $(window).scroll(function () {
        // Get container scroll position
        var fromTop = $(this).scrollTop() + topMenuHeight;

        // The section closest above the current position, whatever the menu order is
        var id = "";
        var closest = -Infinity;
        scrollItems.each(function () {
            var top = $(this).offset().top;
            if (top < fromTop && top > closest) {
                closest = top;
                id = $(this).attr("id");
            }
        });

        if (lastId !== id) {
            lastId = id;
            // Set/remove active class
            menuItems
                .parent().removeClass("active")
                .end().filter("[href='#" + id + "']").parent().addClass("active");
        }
    });

    /* Hero parallax mouse */
    if (matchMedia('only screen and (min-width: 991px)').matches) {
        $(window).on('mousemove', function (e) {
            var w = $(window).width();
            var h = $(window).height();
            var offsetX = 0.5 - e.pageX / w;
            var offsetY = 0.5 - e.pageY / h;

            $(".hero-parallax").each(function (i, el) {
                var offset = parseInt($(el).data('offset'));
                var translate = "translate3d(" + Math.round(offsetX * offset) + "px," + Math.round(offsetY * offset) + "px, 0px)";

                $(el).css({
                    '-webkit-transform': translate,
                    'transform': translate
                });
            });
        });
    }
    /* Portfolio */
    $(function () {
        var filterList = {
            init: function () {
                $('.item-grid').mixItUp({
                    selectors: {
                        target: '.item',
                        filter: '.filter'
                    },
                    load: {
                        filter: 'all'
                    }
                });
            }
        };
        filterList.init();
    });

    /* Social icons on the about photo ring */
    function placeSocialIcons() {
        $(".bix-about-img .inner-item").each(function () {
            var box = $(this);
            var w = box.width();
            var h = box.height();
            var radius = Math.min(200, w / 2, h / 2);
            var half = (h - 2 * radius) / 2;
            var icons = box.find(".box-inner");

            icons.each(function (i) {
                var d = (i - (icons.length - 1) / 2) * 54;
                var straight = Math.max(-half, Math.min(half, d));
                var phi = (d - straight) / radius;

                $(this).css({
                    left: w - radius + radius * Math.cos(phi),
                    top: h / 2 + straight + radius * Math.sin(phi)
                })[0].style.setProperty("--angle", phi + "rad");
            });
        });
    }

    placeSocialIcons();
    $(window).on("load resize", placeSocialIcons);

    /* Testimonials */
    $('.testimonials-slider').owlCarousel({
        loop: true,
        margin: 24,
        responsiveClass: true,
        dots: false,
        nav: false,
        pagination: false,
        autoplay: true,
        autoplaySpeed: 2000,
        autoplayHoverPause: false,
        responsive: {
            0: {
                items: 1,
            }
        }
    });

    /* Blog */
    $('.bix-blog-wrap').owlCarousel({
        loop: true,
        margin: 24,
        responsiveClass: true,
        dots: false,
        nav: false,
        pagination: false,
        responsive: {
            0: {
                items: 1,
            },
            768: {
                items: 2,
            }
        }
    });

    /* Tab to top */
    $(window).scroll(function () {
        if ($(this).scrollTop() > 50) {
            $(".back-to-top").fadeIn();
        } else {
            $(".back-to-top").fadeOut();
        }
    });

    var bixprogressPath = document.querySelector('.back-to-top-wrap path');
    var pathLength = bixprogressPath.getTotalLength();
    bixprogressPath.style.transition = bixprogressPath.style.WebkitTransition = 'none';
    bixprogressPath.style.strokeDasharray = pathLength + ' ' + pathLength;
    bixprogressPath.style.strokeDashoffset = pathLength;
    bixprogressPath.getBoundingClientRect();
    bixprogressPath.style.transition = bixprogressPath.style.WebkitTransition = 'stroke-dashoffset 10ms linear';
    var updateProgress = function () {
        var scroll = $(window).scrollTop();
        var height = $(document).height() - $(window).height();
        var progress = pathLength - (scroll * pathLength / height);
        bixprogressPath.style.strokeDashoffset = progress;
    }
    updateProgress();
    $(window).scroll(updateProgress);
    var offset = 50;
    var duration = 550;
    jQuery(window).on('scroll', function () {
        if (jQuery(this).scrollTop() > offset) {
            jQuery('.back-to-top-wrap').addClass('active-progress');
        } else {
            jQuery('.back-to-top-wrap').removeClass('active-progress');
        }
    });
    jQuery('.back-to-top-wrap').on('click', function (event) {
        event.preventDefault();
        jQuery('html, body').animate({ scrollTop: 0 }, duration);
        return false;
    })

    /* Footer Date */
    var date = new Date().getFullYear();
    document.getElementById("copyright_year").textContent = date;

    /* Skill Progress */
    var forEach = function (array, callback, scope) {
        for (var i = 0; i < array.length; i++) {
            callback.call(scope, i, array[i]);
        }
    };

    var progress = $('#progress');
    var skillsFilled = false;
    $(window).scroll(function () {
        if (progress.length) {
            var oTop = progress.offset().top - window.innerHeight;
            if (!skillsFilled && $(window).scrollTop() > oTop) {
                var max = -219.99078369140625;
                forEach(document.querySelectorAll('.progress'), function (index, value) {
                    var percent = value.getAttribute('data-progress');
                    value.querySelector('.fill').setAttribute('style', 'stroke-dashoffset: ' + ((100 - percent) / 100) * max);
                    value.querySelector('.value').innerHTML = percent + '%';
                });

                skillsFilled = true;
            }
        }
    });

    /* Tools Sidebar */
    $('.bix-tools-sidebar-toggle').on("click", function () {
        $('.bix-tools-sidebar').addClass("open-tools");
        $('.bix-tools-sidebar-overlay').fadeIn();
        $('.bix-tools-sidebar-toggle').hide();
    });
    $('.bix-tools-sidebar-overlay, .close-tools').on("click", function () {
        $('.bix-tools-sidebar').removeClass("open-tools");
        $('.bix-tools-sidebar-overlay').fadeOut();
        $('.bix-tools-sidebar-toggle').fadeIn();
    });

    /* Remember theme choices */
    function remember(key, value) {
        try {
            if (value) {
                localStorage.setItem(key, value);
            } else {
                localStorage.removeItem(key);
            }
        } catch (e) {}
    }

    /* color show */
    $(".bix-color li").on("click", function () {
        $(".bix-color li").removeClass("active-variant");
        $(this).addClass("active-variant");
    });

    $(".color-primary").on("click", function () {
        $("#add_class").remove();
        remember("bix-color", null);
    });

    $.each([1, 2, 3, 4, 5, 6, 7, 8, 9], function (_, n) {
        $(".color-" + n).on("click", function () {
            $("#add_class").remove();
            var colorLink = $(
                '<link rel="stylesheet" href="' + STATIC_URL + 'assets/css/color-' + n + '.css" id="add_class">'
            );
            if ($("#add_dark").length) {
                colorLink.insertBefore("#add_dark");
            } else {
                $("head").append(colorLink);
            }
            remember("bix-color", n);
        });
    });

    /*Dark Light Modes */
    $(".bix-tools-dark .bix-tools-item").on("click", function () {
        $(".active-dark-mode").removeClass("active-dark-mode");
        $(this).addClass("active-dark-mode");
    });
    $(".bix-tools-dark .light").on("click", function () {
        $("#add_dark").remove();
        $("html").removeClass("dark-mode");
        remember("bix-mode", null);
    });
    $(".bix-tools-dark .dark").on("click", function () {
        $("#add_dark").remove();
        $("head").append(
            '<link rel="stylesheet" href="' + STATIC_URL + 'assets/css/dark.css" id="add_dark">'
        );
        $("html").addClass("dark-mode");
        remember("bix-mode", "dark");
    });

    /* Mark the saved choices as active in the tools sidebar */
    if ($("#add_dark").length) {
        $(".active-dark-mode").removeClass("active-dark-mode");
        $(".bix-tools-dark .dark").addClass("active-dark-mode");
    }
    if ($("#add_class").length) {
        var savedColor = $("#add_class").attr("href").match(/color-(\d+)\.css/);
        if (savedColor) {
            $(".bix-color li").removeClass("active-variant");
            $(".bix-color .color-" + savedColor[1]).addClass("active-variant");
        }
    }

    /* Hire popup */
    $(".modal-trigger").on("click", function () {
        $(".bix-modal-overlay").fadeIn();
        $(".bix-modal").fadeIn();
    });
    $(".bix-modal-overlay, .bix-close-modal").on("click", function () {
        $(".bix-modal-overlay").fadeOut();
        $(".bix-modal").fadeOut();
    });

    /* Hire popup tabs */
    var popupTabs = $(".bix-tab-popup");
    var popupPanes = { freelancer: $("#pane-freelancer"), job: $("#pane-job") };

    function switchPopupTab(type) {
        $.each(popupPanes, function (key, pane) {
            pane.toggleClass("tab-active-popup", key === type).toggle(key === type);
        });
        popupTabs.each(function () {
            $(this).toggleClass("active", $(this).data("tab") === type);
        });
    }

    popupTabs.on("click", function (e) {
        e.preventDefault();
        switchPopupTab($(this).data("tab"));
    });
    switchPopupTab("freelancer");
})(jQuery);
/**
 * Patel Trading Co. — Core Navigation, Hero Slider & Accessibility Controls
 */
(function () {
  "use strict";

  const header = document.querySelector(".site-header");
  const backToTop = document.getElementById("back-to-top");

  // Sticky Header Elevation & Back-to-Top Visibility
  function onScroll() {
    const y = window.scrollY || window.pageYOffset;
    if (header) {
      header.classList.toggle("is-scrolled", y > 24);
    }
    if (backToTop) {
      backToTop.classList.toggle("is-visible", y > 400);
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (backToTop) {
    backToTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // Desktop Mega Menu Dropdown
  const megaItems = document.querySelectorAll(".nav-item--has-mega");
  megaItems.forEach(function (item) {
    const trigger = item.querySelector(".nav-link[aria-expanded]");
    if (!trigger) return;

    function openMenu() {
      item.classList.add("is-open");
      trigger.setAttribute("aria-expanded", "true");
    }

    function closeMenu() {
      item.classList.remove("is-open");
      trigger.setAttribute("aria-expanded", "false");
    }

    item.addEventListener("mouseenter", openMenu);
    item.addEventListener("mouseleave", closeMenu);

    trigger.addEventListener("click", function (e) {
      // Allow toggle on keyboard/touch click while keeping href fallback
      const expanded = trigger.getAttribute("aria-expanded") === "true";
      if (e.detail === 0 || window.matchMedia("(hover: none)").matches) {
        e.preventDefault();
        if (expanded) closeMenu();
        else openMenu();
      }
    });

    item.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        closeMenu();
        trigger.focus();
      }
    });
  });

  // Mobile Navigation Drawer
  const mobileToggle = document.getElementById("mobile-menu-toggle");
  const mobileDrawer = document.getElementById("mobile-drawer");
  const mobileClose = document.getElementById("mobile-menu-close");
  const mobileBackdrop = document.querySelector(".mobile-drawer__backdrop");

  function openMobileDrawer() {
    if (!mobileDrawer) return;
    mobileDrawer.classList.add("is-open");
    mobileDrawer.setAttribute("aria-hidden", "false");
    if (mobileToggle) mobileToggle.setAttribute("aria-expanded", "true");
    document.body.style.overflow = "hidden";
    if (mobileClose) mobileClose.focus();
  }

  function closeMobileDrawer() {
    if (!mobileDrawer) return;
    mobileDrawer.classList.remove("is-open");
    mobileDrawer.setAttribute("aria-hidden", "true");
    if (mobileToggle) {
      mobileToggle.setAttribute("aria-expanded", "false");
      mobileToggle.focus();
    }
    document.body.style.overflow = "";
  }

  if (mobileToggle) mobileToggle.addEventListener("click", openMobileDrawer);
  if (mobileClose) mobileClose.addEventListener("click", closeMobileDrawer);
  if (mobileBackdrop) mobileBackdrop.addEventListener("click", closeMobileDrawer);

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && mobileDrawer && mobileDrawer.classList.contains("is-open")) {
      closeMobileDrawer();
    }
  });

  // Hero Swiper Initialization (with reduced-motion support)
  const heroEl = document.querySelector(".hero-swiper");
  if (heroEl && typeof window.Swiper === "function") {
    const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    new window.Swiper(heroEl, {
      loop: false,
      rewind: true,
      speed: prefersReduced ? 0 : 650,
      autoplay: prefersReduced
        ? false
        : {
            delay: 5500,
            disableOnInteraction: true,
          },
      pagination: {
        el: ".hero-swiper .swiper-pagination",
        clickable: true,
      },
      navigation: {
        nextEl: ".hero-swiper .swiper-button-next",
        prevEl: ".hero-swiper .swiper-button-prev",
      },
      a11y: {
        enabled: true,
        prevSlideMessage: "Previous showcase slide",
        nextSlideMessage: "Next showcase slide",
      },
    });
  }

  // Video Showcase Playback & Reduced-Motion Respect
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-showcase-video]").forEach(function (wrapper) {
    const video = wrapper.querySelector("video");
    const btn = wrapper.querySelector("[data-video-toggle]");
    if (!video) return;

    if (reducedMotion) {
      video.removeAttribute("autoplay");
      video.pause();
    }

    if (btn) {
      function syncButton() {
        const paused = video.paused;
        btn.setAttribute("aria-pressed", paused ? "false" : "true");
        btn.textContent = paused ? "Play Video" : "Pause Video";
      }
      syncButton();
      btn.addEventListener("click", function () {
        if (video.paused) {
          video.play().catch(function () {});
        } else {
          video.pause();
        }
        syncButton();
      });
      video.addEventListener("play", syncButton);
      video.addEventListener("pause", syncButton);
    }
  });
})();

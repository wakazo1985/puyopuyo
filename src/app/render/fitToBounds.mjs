// FilePond fitToBounds (MIT, pinned original): preserve subpixel dimensions for Canvas.
export const fitToBounds = (width, height, boundsWidth, boundsHeight) => {
    const resizeFactor = Math.min(boundsWidth / width, boundsHeight / height);
    return {
        width: width * resizeFactor,
        height: height * resizeFactor
    };
};
